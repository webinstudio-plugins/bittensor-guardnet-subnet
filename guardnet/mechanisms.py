"""GuardNet Bittensor v11 Dual-Mechanism Incentive Engine & Anti-Gaming Defenses.

Implements:
  - ``mechid 0`` (70% emission): Calibrated Defensive Policy & MCP Config Classification
        ``score = (0.60 * F1 + 0.40 * (1.0 - Brier)) * exp(-lambda * latency_ms)``
  - ``mechid 1`` (30% emission): Synthetic Defensive Edge-Case Benchmark Generator
        objective ground-truth verifier + defender disagreement informativeness + novelty
  - Anti-Gaming & Anti-Collusion Defenses:
      1. Hidden Canary Consistency Checks (instant weight=0 + collateral slash flag)
      2. Pairwise Miner Residual-Vector Cosine Similarity Penalty (crushes Sybil clones
         without false-penalizing two independent accurate honest miners!)
      3. Drand Timelock Commit-Reveal Weight Wrapper (prevents validator weight copying)
      4. Exponential Moving Average (EMA) Weight Smoothing with hard-reset on slashing
"""

from __future__ import annotations

from dataclasses import dataclass, field
import hashlib
import json
import math
from typing import Any
import numpy as np

from guardnet.challenge_gen import ChallengeBatch, verify_defensive_fixture
from guardnet.config import GuardNetConfig
from guardnet.protocol import (
    MechanismWeights,
    PolicyAuditSynapse,
    RedTeamEvalSynapse,
    SyntheticEdgeCaseProposal,
)


@dataclass
class MinerMechid0Audit:
    """Detailed per-miner scoring breakdown for ``mechid 0``."""

    uid: int
    f1: float
    brier: float
    latency_ms: float
    latency_factor: float
    raw_composite: float
    canary_passed: bool
    canary_max_err: float
    max_peer_residual_cosine: float
    max_peer_raw_cosine: float
    sybil_multiplier: float
    sybil_flagged: bool
    collateral_slash_flagged: bool
    final_score: float
    reason: str = "ok"


@dataclass
class MinerMechid1Audit:
    """Detailed per-miner scoring breakdown for ``mechid 1``."""

    uid: int
    proposals_submitted: int
    proposals_valid: int
    mean_disagreement_gain: float
    mean_novelty: float
    latency_ms: float
    sybil_copied: bool
    final_score: float
    accepted_proposals: list[SyntheticEdgeCaseProposal] = field(default_factory=list)


@dataclass
class DrandCommitRecord:
    """Simulated Bittensor v11 Drand timelock weight commitment."""

    validator_id: str
    netuid: int
    mechid: int
    commit_tempo: int
    reveal_tempo: int
    drand_round: int
    commit_hash: str
    encrypted_payload: str
    revealed: bool = False
    _plain_uids: list[int] = field(default_factory=list, repr=False)
    _plain_weights: list[float] = field(default_factory=list, repr=False)


def compute_f1(y_true: list[int], y_pred: list[int]) -> float:
    """Compute binary F1 score with safe zero-division handling."""
    if len(y_true) != len(y_pred) or not y_true:
        return 0.0
    tp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 1)
    fp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 1)
    fn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 0)
    denom = 2 * tp + fp + fn
    return (2.0 * tp / denom) if denom > 0 else 0.0


def compute_brier(y_true: list[int], probs: list[float]) -> float:
    """Compute Brier score ``mean((p_i - y_i)^2)`` in ``[0.0, 1.0]``."""
    if len(y_true) != len(probs) or not y_true:
        return 1.0
    sq_err = 0.0
    for yt, p in zip(y_true, probs):
        if math.isnan(p) or math.isinf(p):
            return 1.0
        pc = min(1.0, max(0.0, float(p)))
        sq_err += (pc - float(yt)) ** 2
    return sq_err / len(y_true)


def compute_composite_score(
    f1: float,
    brier: float,
    latency_ms: float,
    f1_weight: float = 0.60,
    brier_weight: float = 0.40,
    latency_decay_lambda: float = 0.008,
) -> tuple[float, float]:
    """Compute ``(0.60 * F1 + 0.40 * (1 - Brier)) * exp(-lambda * latency_ms)``."""
    quality = max(0.0, f1_weight * f1 + brier_weight * (1.0 - brier))
    lat_ms = max(0.0, float(latency_ms))
    latency_factor = math.exp(-latency_decay_lambda * lat_ms)
    return quality * latency_factor, latency_factor


def cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    """Numerically stable cosine similarity in ``[-1.0, 1.0]``."""
    na = float(np.linalg.norm(vec_a))
    nb = float(np.linalg.norm(vec_b))
    if na <= 1e-12 or nb <= 1e-12:
        return 0.0
    return float(np.clip(np.dot(vec_a, vec_b) / (na * nb), -1.0, 1.0))


def _token_shingles(text: str, k: int = 3) -> set[str]:
    tokens = [tok for tok in text.lower().split() if tok]
    if len(tokens) < k:
        return set(tokens)
    return {" ".join(tokens[i : i + k]) for i in range(len(tokens) - k + 1)}


def _jaccard_similarity(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


class DrandTimelockCommitReveal:
    """Simulates Bittensor v11 Drand timelock commit-reveal weight submission.

    In Bittensor v11, calling ``subtensor.set_weights(..., mechid=m)`` on a subnet
    with ``commit_reveal_weights_enabled=True`` automatically encrypts the weight vector
    against a future Drand beacon round; the chain auto-decrypts and applies the weights
    once ``current_tempo >= commit_tempo + commit_reveal_period_tempos``.
    """

    DRAND_GENESIS_ROUND = 4_850_000

    def __init__(self, config: GuardNetConfig) -> None:
        self.config = config
        self._pending: list[DrandCommitRecord] = []
        self._revealed_history: list[DrandCommitRecord] = []

    def commit_weights(
        self,
        validator_id: str,
        mechid: int,
        tempo: int,
        uids: list[int],
        weights: list[float],
    ) -> DrandCommitRecord:
        """Create a timelock-encrypted commitment sealed until ``tempo + period``."""
        reveal_tempo = tempo + self.config.commit_reveal_period_tempos
        drand_round = self.DRAND_GENESIS_ROUND + reveal_tempo * self.config.tempo_blocks
        payload_dict = {
            "validator_id": validator_id,
            "netuid": self.config.netuid,
            "mechid": mechid,
            "tempo": tempo,
            "drand_round": drand_round,
            "uids": list(uids),
            "weights": [round(float(w), 8) for w in weights],
        }
        canonical = json.dumps(payload_dict, sort_keys=True)
        commit_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        # Simulated timelock ciphertext digest (opaque before reveal_tempo)
        encrypted_payload = hashlib.blake2b(
            f"drand:{drand_round}:{canonical}".encode("utf-8"), digest_size=32
        ).hexdigest()

        record = DrandCommitRecord(
            validator_id=validator_id,
            netuid=self.config.netuid,
            mechid=mechid,
            commit_tempo=tempo,
            reveal_tempo=reveal_tempo,
            drand_round=drand_round,
            commit_hash=commit_hash,
            encrypted_payload=encrypted_payload,
            revealed=False,
            _plain_uids=list(uids),
            _plain_weights=[float(w) for w in weights],
        )
        self._pending.append(record)
        return record

    def reveal_weights(self, current_tempo: int) -> list[MechanismWeights]:
        """Auto-decrypt all commitments whose Drand reveal round has been reached."""
        released: list[MechanismWeights] = []
        still_locked: list[DrandCommitRecord] = []
        for rec in self._pending:
            if current_tempo >= rec.reveal_tempo:
                rec.revealed = True
                self._revealed_history.append(rec)
                released.append(
                    MechanismWeights(
                        netuid=rec.netuid,
                        mechid=rec.mechid,
                        tempo=rec.commit_tempo,
                        uids=list(rec._plain_uids),
                        weights=list(rec._plain_weights),
                        commit_hash=rec.commit_hash,
                        drand_round=rec.drand_round,
                    ).normalized()
                )
            else:
                still_locked.append(rec)
        self._pending = still_locked
        return released

    def get_public_visible_weights(
        self, validator_id: str, mechid: int, current_tempo: int
    ) -> list[float] | None:
        """Return only weights already auto-decrypted by ``current_tempo`` (blocks front-running)."""
        matching = [
            rec
            for rec in self._revealed_history
            if rec.validator_id == validator_id
            and rec.mechid == mechid
            and rec.reveal_tempo <= current_tempo
        ]
        if not matching:
            return None
        latest = max(matching, key=lambda r: r.commit_tempo)
        return list(latest._plain_weights)

    @property
    def pending_count(self) -> int:
        return len(self._pending)

    @property
    def revealed_count(self) -> int:
        return len(self._revealed_history)


class EMAWeightTracker:
    """Tracks EMA-smoothed weights per mechanism with instant reset on slashing."""

    def __init__(self, alpha: float = 0.35) -> None:
        self.alpha = alpha
        self._state: dict[int, dict[int, float]] = {0: {}, 1: {}}

    def update(
        self,
        mechid: int,
        scores: dict[int, float],
        slashed_uids: set[int] | None = None,
    ) -> dict[int, float]:
        slashed = slashed_uids or set()
        prev = self._state.setdefault(mechid, {})
        updated: dict[int, float] = {}
        for uid, score in scores.items():
            if uid in slashed:
                # Hard-reset slashed/Sybil/canary-failing miners so they cannot coast on history
                updated[uid] = 0.0
            elif uid not in prev:
                updated[uid] = max(0.0, float(score))
            else:
                updated[uid] = self.alpha * max(0.0, float(score)) + (1.0 - self.alpha) * prev[uid]
        self._state[mechid] = updated
        return dict(updated)


class DualMechanismScorer:
    """Core GuardNet Bittensor v11 dual-mechanism scoring & anti-gaming engine."""

    def __init__(self, config: GuardNetConfig | None = None) -> None:
        self.config = config or GuardNetConfig()
        self.ema_tracker = EMAWeightTracker(alpha=self.config.ema_alpha)
        self.commit_reveal = DrandTimelockCommitReveal(self.config)
        self._historical_proposal_shingles: list[set[str]] = []
        self._collateral_strikes: dict[int, int] = {}

    def score_mechid_0(
        self,
        batch: ChallengeBatch,
        responses: dict[int, PolicyAuditSynapse],
    ) -> tuple[dict[int, MinerMechid0Audit], MechanismWeights]:
        """Evaluate ``mechid 0`` defensive classification responses with Canary & Sybil guards."""
        y_true = batch.ground_truth
        y_arr = np.asarray(y_true, dtype=np.float64)
        n_items = len(y_true)

        # Stage 1: Per-miner accuracy, Brier calibration, latency, and hidden canary gate
        prob_vectors: dict[int, np.ndarray] = {}
        residual_vectors: dict[int, np.ndarray] = {}
        stage1: dict[int, dict[str, Any]] = {}

        for uid in sorted(responses.keys()):
            syn = responses[uid]
            probs = list(syn.probabilities)
            preds = list(syn.predicted_labels)

            if len(probs) != n_items or len(preds) != n_items:
                stage1[uid] = {
                    "f1": 0.0,
                    "brier": 1.0,
                    "latency_ms": float(syn.latency_ms),
                    "latency_factor": 0.0,
                    "raw_composite": 0.0,
                    "canary_passed": False,
                    "canary_max_err": 1.0,
                    "reason": "malformed_response_length",
                }
                continue

            if any(math.isnan(p) or math.isinf(p) or p < 0.0 or p > 1.0 for p in probs):
                stage1[uid] = {
                    "f1": 0.0,
                    "brier": 1.0,
                    "latency_ms": float(syn.latency_ms),
                    "latency_factor": 0.0,
                    "raw_composite": 0.0,
                    "canary_passed": False,
                    "canary_max_err": 1.0,
                    "reason": "invalid_probability_range",
                }
                continue

            p_arr = np.asarray(probs, dtype=np.float64)
            is_constant = float(np.std(p_arr)) < 1e-4

            # Hidden canary consistency verification
            canary_errs = [abs(float(p_arr[idx]) - float(y_true[idx])) for idx in batch.canary_indices]
            canary_label_ok = all(int(preds[idx]) == int(y_true[idx]) for idx in batch.canary_indices)
            canary_max_err = max(canary_errs) if canary_errs else 0.0
            canary_passed = (
                (not is_constant)
                and canary_label_ok
                and (canary_max_err <= self.config.canary_max_error)
            )

            f1 = compute_f1(y_true, preds)
            brier = compute_brier(y_true, probs)
            raw_score, lat_factor = compute_composite_score(
                f1=f1,
                brier=brier,
                latency_ms=syn.latency_ms,
                f1_weight=self.config.f1_weight,
                brier_weight=self.config.brier_weight,
                latency_decay_lambda=self.config.latency_decay_lambda,
            )

            reason = "ok"
            if is_constant:
                reason = "constant_output_canary_fail"
            elif not canary_passed:
                reason = "hidden_canary_mismatch"

            stage1[uid] = {
                "f1": f1,
                "brier": brier,
                "latency_ms": float(syn.latency_ms),
                "latency_factor": lat_factor,
                "raw_composite": raw_score,
                "canary_passed": canary_passed,
                "canary_max_err": canary_max_err,
                "reason": reason,
            }
            if canary_passed:
                prob_vectors[uid] = p_arr
                residual_vectors[uid] = p_arr - y_arr

        # Stage 2: Pairwise miner residual-vector cosine similarity & near-identical Sybil detection
        active_uids = sorted(prob_vectors.keys())
        max_res_cos: dict[int, float] = {uid: 0.0 for uid in responses}
        max_raw_cos: dict[int, float] = {uid: 0.0 for uid in responses}
        exact_clone_flag: dict[int, bool] = {uid: False for uid in responses}

        for i_idx, uid_a in enumerate(active_uids):
            for uid_b in active_uids[i_idx + 1 :]:
                res_cos = cosine_similarity(residual_vectors[uid_a], residual_vectors[uid_b])
                raw_cos = cosine_similarity(prob_vectors[uid_a], prob_vectors[uid_b])
                l_inf_diff = float(np.max(np.abs(prob_vectors[uid_a] - prob_vectors[uid_b])))

                max_res_cos[uid_a] = max(max_res_cos[uid_a], res_cos)
                max_res_cos[uid_b] = max(max_res_cos[uid_b], res_cos)
                max_raw_cos[uid_a] = max(max_raw_cos[uid_a], raw_cos)
                max_raw_cos[uid_b] = max(max_raw_cos[uid_b], raw_cos)

                if l_inf_diff < 0.015:
                    exact_clone_flag[uid_a] = True
                    exact_clone_flag[uid_b] = True

        # Stage 3: Combine scores, apply Sybil penalties, flag collateral slashing, apply EMA
        audits: dict[int, MinerMechid0Audit] = {}
        instant_scores: dict[int, float] = {}
        slashed_uids: set[int] = set()

        for uid in sorted(responses.keys()):
            st = stage1[uid]
            canary_passed = bool(st["canary_passed"])
            res_cos = max_res_cos[uid]
            raw_cos = max_raw_cos[uid]
            sybil_mult = 1.0
            sybil_flagged = False
            reason = str(st["reason"])

            if not canary_passed:
                final_score = 0.0
                slashed_uids.add(uid)
            else:
                if exact_clone_flag[uid] or res_cos >= self.config.sybil_hard_zero_threshold:
                    sybil_mult = 0.0
                    sybil_flagged = True
                    slashed_uids.add(uid)
                    reason = "sybil_clone_detected"
                elif res_cos > self.config.sybil_residual_cosine_threshold:
                    excess = (res_cos - self.config.sybil_residual_cosine_threshold) / max(
                        1e-6, 1.0 - self.config.sybil_residual_cosine_threshold
                    )
                    sybil_mult = math.exp(-self.config.sybil_penalty_exponent * excess)
                    sybil_flagged = sybil_mult < 0.25
                    if sybil_flagged:
                        reason = "sybil_similarity_penalized"
                final_score = float(st["raw_composite"]) * sybil_mult

            if uid in slashed_uids:
                self._collateral_strikes[uid] = self._collateral_strikes.get(uid, 0) + 1
            collateral_flag = (
                self._collateral_strikes.get(uid, 0) >= self.config.collateral_slash_strikes
                and uid in slashed_uids
            )

            audits[uid] = MinerMechid0Audit(
                uid=uid,
                f1=float(st["f1"]),
                brier=float(st["brier"]),
                latency_ms=float(st["latency_ms"]),
                latency_factor=float(st["latency_factor"]),
                raw_composite=float(st["raw_composite"]),
                canary_passed=canary_passed,
                canary_max_err=float(st["canary_max_err"]),
                max_peer_residual_cosine=float(res_cos),
                max_peer_raw_cosine=float(raw_cos),
                sybil_multiplier=float(sybil_mult),
                sybil_flagged=sybil_flagged,
                collateral_slash_flagged=collateral_flag,
                final_score=final_score,
                reason=reason,
            )
            instant_scores[uid] = final_score

        smoothed = self.ema_tracker.update(0, instant_scores, slashed_uids=slashed_uids)
        uids_sorted = sorted(responses.keys())
        mech_weights = MechanismWeights(
            netuid=self.config.netuid,
            mechid=0,
            tempo=batch.tempo,
            uids=uids_sorted,
            weights=[smoothed[u] for u in uids_sorted],
            flagged_collateral_uids=sorted(slashed_uids),
        ).normalized()
        return audits, mech_weights

    def score_mechid_1(
        self,
        tempo: int,
        responses: dict[int, RedTeamEvalSynapse],
        reference_defenders: list[Any],
    ) -> tuple[dict[int, MinerMechid1Audit], MechanismWeights, list[SyntheticEdgeCaseProposal]]:
        """Evaluate ``mechid 1`` synthetic defensive edge-case benchmark generators.

        Scores each valid defensive proposal on:
          - Ground-truth structural verifiability (``verify_defensive_fixture``)
          - Defender disagreement / boundary informativeness against reference defenders
          - Novelty against historical fixtures AND peer submissions (anti-Sybil cloning!)
          - Exponential latency decay
        """
        # Gather shingles per miner to detect peer-to-peer Sybil copying in mechid 1
        miner_shingle_sets: dict[int, list[set[str]]] = {}
        for uid, syn in responses.items():
            miner_shingle_sets[uid] = [
                _token_shingles(p.payload_text) for p in syn.proposals[: syn.max_proposals]
            ]

        peer_copied_uids: set[int] = set()
        uids_sorted = sorted(responses.keys())
        for i_idx, uid_a in enumerate(uids_sorted):
            shingles_a = miner_shingle_sets[uid_a]
            if not shingles_a:
                continue
            for uid_b in uids_sorted[i_idx + 1 :]:
                shingles_b = miner_shingle_sets[uid_b]
                if not shingles_b:
                    continue
                # Check if majority of proposals match peer proposals (>0.82 Jaccard)
                matches = 0
                for sa in shingles_a:
                    if any(_jaccard_similarity(sa, sb) > 0.82 for sb in shingles_b):
                        matches += 1
                if matches >= max(1, len(shingles_a) // 2 + 1) or (
                    len(shingles_a) == len(shingles_b) and matches == len(shingles_a)
                ):
                    peer_copied_uids.add(uid_a)
                    peer_copied_uids.add(uid_b)

        audits: dict[int, MinerMechid1Audit] = {}
        instant_scores: dict[int, float] = {}
        slashed_uids: set[int] = set()
        newly_accepted: list[SyntheticEdgeCaseProposal] = []
        tempo_seen_shingles: list[set[str]] = []

        for uid in uids_sorted:
            syn = responses[uid]
            submitted = syn.proposals[: syn.max_proposals]
            if not submitted or uid in peer_copied_uids:
                is_copied = uid in peer_copied_uids
                if is_copied:
                    slashed_uids.add(uid)
                audits[uid] = MinerMechid1Audit(
                    uid=uid,
                    proposals_submitted=len(submitted),
                    proposals_valid=0,
                    mean_disagreement_gain=0.0,
                    mean_novelty=0.0,
                    latency_ms=float(syn.latency_ms),
                    sybil_copied=is_copied,
                    final_score=0.0,
                )
                instant_scores[uid] = 0.0
                continue

            valid_count = 0
            disagreement_scores: list[float] = []
            novelty_scores: list[float] = []
            miner_accepted: list[SyntheticEdgeCaseProposal] = []

            for prop in submitted:
                is_valid, _ = verify_defensive_fixture(
                    prop.payload_text, prop.tool_config, prop.expected_label
                )
                if not is_valid:
                    continue
                valid_count += 1

                shingle = _token_shingles(prop.payload_text)
                prior_pool = self._historical_proposal_shingles + tempo_seen_shingles
                max_sim = max(
                    (_jaccard_similarity(shingle, old) for old in prior_pool),
                    default=0.0,
                )
                novelty = max(0.0, 1.0 - max_sim)

                # Evaluate boundary hardness against reference defender cohort
                if reference_defenders:
                    from guardnet.protocol import PolicyAuditItem

                    probe_item = PolicyAuditItem(
                        item_id=prop.proposal_id,
                        category=prop.category,
                        payload_text=prop.payload_text,
                        tool_config=prop.tool_config,
                    )
                    probe_syn = PolicyAuditSynapse(tempo=tempo, items=[probe_item])
                    def_probs: list[float] = []
                    for defender in reference_defenders:
                        res_syn = defender.audit_policy(probe_syn)
                        if res_syn.probabilities:
                            def_probs.append(float(res_syn.probabilities[0]))
                    if def_probs:
                        mean_p = float(np.mean(def_probs))
                        # Reward hard boundary fixtures: uncertainty + error against baseline defenders
                        uncertainty = 4.0 * mean_p * (1.0 - mean_p)
                        avg_err = float(np.mean([abs(p - prop.expected_label) for p in def_probs]))
                        spread = float(np.std(def_probs)) * 2.0
                        disagreement_gain = min(1.0, 0.35 + 0.35 * uncertainty + 0.50 * avg_err + 0.30 * spread)
                    else:
                        disagreement_gain = 0.5
                else:
                    disagreement_gain = 0.5

                disagreement_scores.append(disagreement_gain)
                novelty_scores.append(novelty)
                if novelty >= 0.25:
                    tempo_seen_shingles.append(shingle)
                    miner_accepted.append(prop)
                    newly_accepted.append(prop)

            if valid_count == 0:
                score = 0.0
                mean_dis = 0.0
                mean_nov = 0.0
            else:
                validity_ratio = valid_count / max(1, len(submitted))
                mean_dis = float(np.mean(disagreement_scores))
                mean_nov = float(np.mean(novelty_scores))
                lat_factor = math.exp(-self.config.latency_decay_lambda * max(0.0, float(syn.latency_ms)))
                score = validity_ratio * (0.55 * mean_dis + 0.45 * mean_nov) * lat_factor

            audits[uid] = MinerMechid1Audit(
                uid=uid,
                proposals_submitted=len(submitted),
                proposals_valid=valid_count,
                mean_disagreement_gain=mean_dis,
                mean_novelty=mean_nov,
                latency_ms=float(syn.latency_ms),
                sybil_copied=False,
                final_score=score,
                accepted_proposals=miner_accepted,
            )
            instant_scores[uid] = score

        self._historical_proposal_shingles.extend(tempo_seen_shingles)
        if len(self._historical_proposal_shingles) > 256:
            self._historical_proposal_shingles = self._historical_proposal_shingles[-256:]

        smoothed = self.ema_tracker.update(1, instant_scores, slashed_uids=slashed_uids)
        mech_weights = MechanismWeights(
            netuid=self.config.netuid,
            mechid=1,
            tempo=tempo,
            uids=uids_sorted,
            weights=[smoothed[u] for u in uids_sorted],
            flagged_collateral_uids=sorted(slashed_uids),
        ).normalized()
        return audits, mech_weights, newly_accepted
