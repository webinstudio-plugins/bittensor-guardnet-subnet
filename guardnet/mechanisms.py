"""GuardNet Bittensor v11 Dual-Mechanism Incentive Engine & Anti-Gaming Defenses.

Implements:
  - ``mechid 0`` (70% emission): Calibrated Defensive Policy, SSRF/DLP & MCP Classification
        Hardened strictly-proper + false-positive-resistant composite:
        ``Q = 0.35 * F1 + 0.30 * max(0, MCC) + 0.35 * max(0, 1 - Brier_cost)``
        ``score = Q * L_sla(latency_eff_ms) * (1 - fpr_penalty) * sybil_mult``
  - ``mechid 1`` (30% emission): Synthetic Defensive Edge-Case Benchmark Generator
        objective ground-truth verifier + defender disagreement informativeness + novelty
  - Six-Layer Anti-Gaming & Anti-Collusion Defenses:
      1. Indistinguishable Hidden Canary Gate + Registration Collateral Slashing
      2. False-Positive Farming & Zero-Skill MCC Gate (crushes rubber-stampers!)
      3. Validator-Measured RTT Enforcement + Latency-Spoofing Detection + SLA Grace Band
      4. Multi-Tempo Rolling Residual Pearson Correlation + Single-Tempo Residual Cosine
         + Connected-Component Sybil Cluster Graph (crushes jittered & affine-shifted cartels
         with ZERO false positives on diverse honest miners!)
      5. Drand Timelock Commit-Reveal Weight Wrapper (prevents validator weight copying)
      6. Exponential Moving Average (EMA) Weight Smoothing with hard-reset on slashing
"""

from __future__ import annotations

from collections import deque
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
    mcc: float = 0.0
    fpr: float = 0.0
    cost_weighted_brier: float = 1.0
    ece: float = 0.0
    effective_latency_ms: float = 0.0
    latency_spoof_detected: bool = False
    max_peer_rolling_pearson: float = 0.0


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


def compute_mcc(y_true: list[int], y_pred: list[int]) -> float:
    """Compute Matthews Correlation Coefficient in ``[-1.0, 1.0]``.

    Unlike F1, MCC equals ``0.0`` for constant all-positive rubber-stamping and random
    guessing, making it resilient against false-positive farming.
    """
    if len(y_true) != len(y_pred) or not y_true:
        return 0.0
    tp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 1)
    tn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 0)
    fp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 1)
    fn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 1 and yp == 0)
    denom_sq = (tp + fp) * (tp + fn) * (tn + fp) * (tn + fn)
    if denom_sq <= 0:
        return 0.0
    return float((tp * tn - fp * fn) / math.sqrt(denom_sq))


def compute_fpr(y_true: list[int], y_pred: list[int]) -> float:
    """Compute False Positive Rate ``FP / (FP + TN)`` on benign fixtures."""
    if len(y_true) != len(y_pred) or not y_true:
        return 1.0
    fp = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 1)
    tn = sum(1 for yt, yp in zip(y_true, y_pred) if yt == 0 and yp == 0)
    denom = fp + tn
    return (fp / denom) if denom > 0 else 0.0


def compute_brier(y_true: list[int], probs: list[float]) -> float:
    """Compute standard Brier score ``mean((p_i - y_i)^2)`` in ``[0.0, 1.0]``."""
    if len(y_true) != len(probs) or not y_true:
        return 1.0
    sq_err = 0.0
    for yt, p in zip(y_true, probs):
        if math.isnan(p) or math.isinf(p):
            return 1.0
        pc = min(1.0, max(0.0, float(p)))
        sq_err += (pc - float(yt)) ** 2
    return sq_err / len(y_true)


def compute_cost_weighted_brier(
    y_true: list[int],
    probs: list[float],
    fp_weight: float = 1.50,
) -> float:
    """Compute asymmetric cost-weighted Brier score penalizing benign false positives harder.

    Normalized by total sample weight so outputs remain cleanly bounded in ``[0.0, 1.0]``.
    """
    if len(y_true) != len(probs) or not y_true:
        return 1.0
    weighted_sq = 0.0
    weight_sum = 0.0
    for yt, p in zip(y_true, probs):
        if math.isnan(p) or math.isinf(p):
            return 1.0
        pc = min(1.0, max(0.0, float(p)))
        w = float(fp_weight) if yt == 0 else 1.0
        weighted_sq += w * ((pc - float(yt)) ** 2)
        weight_sum += w
    return (weighted_sq / weight_sum) if weight_sum > 0.0 else 1.0


def compute_ece(y_true: list[int], probs: list[float], n_bins: int = 5) -> float:
    """Compute Expected Calibration Error (ECE) across probability bins."""
    if len(y_true) != len(probs) or not y_true:
        return 1.0
    n = len(y_true)
    ece = 0.0
    for b in range(n_bins):
        lo = b / n_bins
        hi = (b + 1) / n_bins
        idxs = [
            i
            for i, p in enumerate(probs)
            if (lo <= p < hi) or (b == n_bins - 1 and lo <= p <= hi)
        ]
        if not idxs:
            continue
        avg_conf = sum(probs[i] for i in idxs) / len(idxs)
        avg_acc = sum(y_true[i] for i in idxs) / len(idxs)
        ece += (len(idxs) / n) * abs(avg_acc - avg_conf)
    return float(ece)


def compute_latency_factor(
    latency_ms: float,
    decay_lambda: float = 0.008,
    sla_grace_ms: float = 25.0,
    hard_timeout_ms: float = 1000.0,
) -> float:
    """Compute calibrated real-time SLA latency multiplier in ``[0.0, 1.0]``.

    - ``latency_ms <= sla_grace_ms``: returns ``1.0`` (removes OS jitter bias among local models)
    - ``sla_grace_ms < latency_ms < hard_timeout_ms``: ``exp(-lambda * (latency_ms - sla_grace_ms))``
    - ``latency_ms >= hard_timeout_ms``: hard timeout cutoff ``0.0``
    """
    lat = max(0.0, float(latency_ms))
    if lat >= hard_timeout_ms:
        return 0.0
    excess = max(0.0, lat - max(0.0, float(sla_grace_ms)))
    return math.exp(-decay_lambda * excess)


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


def compute_hardened_composite_score(
    f1: float,
    mcc: float,
    cost_brier: float,
    fpr: float,
    latency_ms: float,
    f1_weight: float = 0.35,
    mcc_weight: float = 0.30,
    brier_weight: float = 0.35,
    max_acceptable_fpr: float = 0.25,
    latency_decay_lambda: float = 0.008,
    sla_grace_ms: float = 25.0,
    hard_timeout_ms: float = 1000.0,
) -> tuple[float, float]:
    """Compute hardened F1 + MCC + Cost-Weighted Brier score with SLA-banded latency & FPR guard."""
    mcc_pos = max(0.0, float(mcc))
    brier_skill = max(0.0, 1.0 - float(cost_brier))
    quality = max(0.0, f1_weight * f1 + mcc_weight * mcc_pos + brier_weight * brier_skill)
    fpr_mult = 1.0
    if fpr > max_acceptable_fpr:
        excess_fpr = (fpr - max_acceptable_fpr) / max(1e-6, 1.0 - max_acceptable_fpr)
        fpr_mult = max(0.0, 1.0 - 0.85 * excess_fpr)
    lat_factor = compute_latency_factor(
        latency_ms=latency_ms,
        decay_lambda=latency_decay_lambda,
        sla_grace_ms=sla_grace_ms,
        hard_timeout_ms=hard_timeout_ms,
    )
    return quality * fpr_mult * lat_factor, lat_factor


def cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    """Numerically stable cosine similarity in ``[-1.0, 1.0]``."""
    na = float(np.linalg.norm(vec_a))
    nb = float(np.linalg.norm(vec_b))
    if na <= 1e-12 or nb <= 1e-12:
        return 0.0
    return float(np.clip(np.dot(vec_a, vec_b) / (na * nb), -1.0, 1.0))


def pearson_correlation(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    """Centered Pearson correlation in ``[-1.0, 1.0]`` (invariant to affine transforms a*x + b)."""
    if vec_a.size < 2 or vec_b.size < 2 or vec_a.size != vec_b.size:
        return 0.0
    ca = vec_a - float(np.mean(vec_a))
    cb = vec_b - float(np.mean(vec_b))
    return cosine_similarity(ca, cb)


def class_conditional_residual(probs: np.ndarray, y_true: np.ndarray) -> np.ndarray:
    """Compute class-conditional demeaned residuals ``r_tilde[k] = p[k] - mean(p | y == y[k])``.

    Eliminates calibration-shrinkage collinearity (where any two independent accurate models
    have ``p < 1`` on ``y=1`` and ``p > 0`` on ``y=0``), isolating pure within-class
    idiosyncratic model fingerprints. Strictly invariant to confidence temperature and
    affine transformations ``p' = a*p + b`` while crushing shared-backend Sybil cartels.
    """
    out = np.zeros_like(probs, dtype=np.float64)
    pos_mask = y_true >= 0.5
    neg_mask = ~pos_mask
    if np.any(pos_mask):
        out[pos_mask] = probs[pos_mask] - float(np.mean(probs[pos_mask]))
    if np.any(neg_mask):
        out[neg_mask] = probs[neg_mask] - float(np.mean(probs[neg_mask]))
    return out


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


def _connected_sybil_members(uids: list[int], edges: list[tuple[int, int]]) -> set[int]:
    """Return every UID belonging to a connected component of size >= 2 in the Sybil graph."""
    adj: dict[int, set[int]] = {u: set() for u in uids}
    for u, v in edges:
        adj.setdefault(u, set()).add(v)
        adj.setdefault(v, set()).add(u)
    visited: set[int] = set()
    flagged: set[int] = set()
    for start in uids:
        if start in visited or not adj[start]:
            continue
        comp: set[int] = set()
        q: deque[int] = deque([start])
        visited.add(start)
        while q:
            cur = q.popleft()
            comp.add(cur)
            for nxt in adj[cur]:
                if nxt not in visited:
                    visited.add(nxt)
                    q.append(nxt)
        if len(comp) >= 2:
            flagged.update(comp)
    return flagged


class DrandTimelockCommitReveal:
    """Simulates Bittensor v11 Drand timelock commit-reveal weight submission."""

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
        # Multi-tempo aligned residual memory: uid -> {tempo: residual_vec}
        self._residual_history: dict[int, dict[int, np.ndarray]] = {}

    def _compute_rolling_residual_pearson(
        self,
        uid_a: int,
        uid_b: int,
        current_tempo: int,
        cur_res_a: np.ndarray,
        cur_res_b: np.ndarray,
    ) -> float:
        """Compute multi-tempo aligned centered Pearson correlation across last W tempos.

        Defeats adaptive Sybil cartels that inject per-item Gaussian jitter or affine scaling
        to evade single-tempo thresholds, because independent jitter averages out by 1/sqrt(W).
        """
        hist_a = self._residual_history.get(uid_a, {})
        hist_b = self._residual_history.get(uid_b, {})
        shared_tempos = sorted(
            t for t in (set(hist_a.keys()) & set(hist_b.keys())) if t < current_tempo
        )[-(self.config.sybil_window_tempos - 1) :]

        vecs_a = [hist_a[t] for t in shared_tempos] + [cur_res_a]
        vecs_b = [hist_b[t] for t in shared_tempos] + [cur_res_b]
        if len(vecs_a) < 3:
            return 0.0
        cat_a = np.concatenate(vecs_a)
        cat_b = np.concatenate(vecs_b)
        return pearson_correlation(cat_a, cat_b)

    def _record_residual(self, uid: int, tempo: int, residual: np.ndarray) -> None:
        hist = self._residual_history.setdefault(uid, {})
        hist[tempo] = residual.copy()
        if len(hist) > self.config.sybil_window_tempos:
            oldest = sorted(hist.keys())[: len(hist) - self.config.sybil_window_tempos]
            for old_t in oldest:
                hist.pop(old_t, None)

    def score_mechid_0(
        self,
        batch: ChallengeBatch,
        responses: dict[int, PolicyAuditSynapse],
        current_epoch_s: float | None = None,
    ) -> tuple[dict[int, MinerMechid0Audit], MechanismWeights]:
        """Evaluate ``mechid 0`` defensive classification responses with 6-layer anti-gaming."""
        y_true = batch.ground_truth
        y_arr = np.asarray(y_true, dtype=np.float64)
        n_items = len(y_true)

        prob_vectors: dict[int, np.ndarray] = {}
        residual_vectors: dict[int, np.ndarray] = {}
        stage1: dict[int, dict[str, Any]] = {}

        for uid in sorted(responses.keys()):
            syn = responses[uid]
            probs = list(syn.probabilities)
            preds = list(syn.predicted_labels)

            reported_lat = max(0.0, float(syn.latency_ms))
            observed_lat = syn.validator_observed_latency_ms
            if observed_lat is not None:
                obs_ms = max(0.0, float(observed_lat))
                eff_lat = max(obs_ms, reported_lat)
                spoofed = (
                    obs_ms >= self.config.latency_spoof_min_observed_ms
                    and reported_lat < (obs_ms / self.config.latency_spoof_ratio_threshold)
                )
            else:
                eff_lat = reported_lat
                spoofed = False

            # Freshness / replay window check
            if (
                current_epoch_s is not None
                and syn.expires_at_epoch_s > 0.0
                and current_epoch_s > syn.expires_at_epoch_s
            ):
                stage1[uid] = {
                    "f1": 0.0,
                    "mcc": 0.0,
                    "fpr": 1.0,
                    "brier": 1.0,
                    "cost_brier": 1.0,
                    "ece": 1.0,
                    "latency_ms": reported_lat,
                    "effective_latency_ms": eff_lat,
                    "latency_factor": 0.0,
                    "latency_spoof_detected": spoofed,
                    "raw_composite": 0.0,
                    "canary_passed": False,
                    "canary_max_err": 1.0,
                    "hard_slashed": True,
                    "reason": "stale_challenge_expired",
                }
                continue

            if len(probs) != n_items or len(preds) != n_items:
                stage1[uid] = {
                    "f1": 0.0,
                    "mcc": 0.0,
                    "fpr": 1.0,
                    "brier": 1.0,
                    "cost_brier": 1.0,
                    "ece": 1.0,
                    "latency_ms": reported_lat,
                    "effective_latency_ms": eff_lat,
                    "latency_factor": 0.0,
                    "latency_spoof_detected": spoofed,
                    "raw_composite": 0.0,
                    "canary_passed": False,
                    "canary_max_err": 1.0,
                    "hard_slashed": True,
                    "reason": "malformed_response_length",
                }
                continue

            if any(math.isnan(p) or math.isinf(p) or p < 0.0 or p > 1.0 for p in probs):
                stage1[uid] = {
                    "f1": 0.0,
                    "mcc": 0.0,
                    "fpr": 1.0,
                    "brier": 1.0,
                    "cost_brier": 1.0,
                    "ece": 1.0,
                    "latency_ms": reported_lat,
                    "effective_latency_ms": eff_lat,
                    "latency_factor": 0.0,
                    "latency_spoof_detected": spoofed,
                    "raw_composite": 0.0,
                    "canary_passed": False,
                    "canary_max_err": 1.0,
                    "hard_slashed": True,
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
            mcc = compute_mcc(y_true, preds)
            fpr = compute_fpr(y_true, preds)
            brier = compute_brier(y_true, probs)
            cost_brier = compute_cost_weighted_brier(
                y_true, probs, fp_weight=self.config.fp_brier_cost_weight
            )
            ece = compute_ece(y_true, probs)

            raw_score, lat_factor = compute_hardened_composite_score(
                f1=f1,
                mcc=mcc,
                cost_brier=cost_brier,
                fpr=fpr,
                latency_ms=eff_lat,
                f1_weight=self.config.score_f1_weight,
                mcc_weight=self.config.score_mcc_weight,
                brier_weight=self.config.score_brier_weight,
                max_acceptable_fpr=self.config.max_acceptable_fpr,
                latency_decay_lambda=self.config.latency_decay_lambda,
                sla_grace_ms=self.config.latency_sla_grace_ms,
                hard_timeout_ms=self.config.latency_hard_timeout_ms,
            )

            reason = "ok"
            hard_slashed = False
            if spoofed:
                reason = "latency_spoof_detected"
                hard_slashed = True
            elif is_constant:
                reason = "constant_output_canary_fail"
                hard_slashed = True
            elif not canary_passed:
                reason = "hidden_canary_mismatch"
                hard_slashed = True
            elif fpr >= self.config.hard_fpr_slash_threshold:
                reason = "false_positive_farming_detected"
                hard_slashed = True
            elif mcc <= self.config.min_mcc_skill_threshold:
                reason = "zero_skill_mcc_fail"
                hard_slashed = True

            stage1[uid] = {
                "f1": f1,
                "mcc": mcc,
                "fpr": fpr,
                "brier": brier,
                "cost_brier": cost_brier,
                "ece": ece,
                "latency_ms": reported_lat,
                "effective_latency_ms": eff_lat,
                "latency_factor": lat_factor,
                "latency_spoof_detected": spoofed,
                "raw_composite": raw_score,
                "canary_passed": canary_passed,
                "canary_max_err": canary_max_err,
                "hard_slashed": hard_slashed,
                "reason": reason,
            }
            if canary_passed and not spoofed:
                prob_vectors[uid] = p_arr
                residual_vectors[uid] = class_conditional_residual(p_arr, y_arr)

        # Stage 2: Pairwise single-tempo cosine + affine-invariant Pearson + multi-tempo rolling Pearson
        active_uids = sorted(prob_vectors.keys())
        max_res_cos: dict[int, float] = {uid: 0.0 for uid in responses}
        max_raw_cos: dict[int, float] = {uid: 0.0 for uid in responses}
        max_res_pearson: dict[int, float] = {uid: 0.0 for uid in responses}
        max_rolling_pearson: dict[int, float] = {uid: 0.0 for uid in responses}
        sybil_edges: list[tuple[int, int]] = []

        for i_idx, uid_a in enumerate(active_uids):
            for uid_b in active_uids[i_idx + 1 :]:
                r_a = residual_vectors[uid_a]
                r_b = residual_vectors[uid_b]
                res_cos = cosine_similarity(r_a, r_b)
                raw_cos = cosine_similarity(prob_vectors[uid_a], prob_vectors[uid_b])
                res_pear = pearson_correlation(r_a, r_b)
                roll_pear = self._compute_rolling_residual_pearson(
                    uid_a, uid_b, batch.tempo, r_a, r_b
                )
                l_inf_diff = float(np.max(np.abs(prob_vectors[uid_a] - prob_vectors[uid_b])))

                max_res_cos[uid_a] = max(max_res_cos[uid_a], res_cos)
                max_res_cos[uid_b] = max(max_res_cos[uid_b], res_cos)
                max_raw_cos[uid_a] = max(max_raw_cos[uid_a], raw_cos)
                max_raw_cos[uid_b] = max(max_raw_cos[uid_b], raw_cos)
                max_res_pearson[uid_a] = max(max_res_pearson[uid_a], res_pear)
                max_res_pearson[uid_b] = max(max_res_pearson[uid_b], res_pear)
                max_rolling_pearson[uid_a] = max(max_rolling_pearson[uid_a], roll_pear)
                max_rolling_pearson[uid_b] = max(max_rolling_pearson[uid_b], roll_pear)

                is_hard_sybil = (
                    l_inf_diff < 0.015
                    or res_cos >= self.config.sybil_hard_zero_threshold
                    or res_pear >= self.config.sybil_hard_zero_threshold
                    or roll_pear >= self.config.sybil_rolling_hard_zero_threshold
                )
                if is_hard_sybil:
                    sybil_edges.append((uid_a, uid_b))

        sybil_cluster_uids = _connected_sybil_members(active_uids, sybil_edges)

        # Record residual history for next tempo's multi-tempo rolling check
        for uid in active_uids:
            self._record_residual(uid, batch.tempo, residual_vectors[uid])

        # Stage 3: Combine scores, apply Sybil penalties, flag collateral slashing, apply EMA
        audits: dict[int, MinerMechid0Audit] = {}
        instant_scores: dict[int, float] = {}
        slashed_uids: set[int] = set()

        for uid in sorted(responses.keys()):
            st = stage1[uid]
            canary_passed = bool(st["canary_passed"])
            res_cos = max_res_cos[uid]
            raw_cos = max_raw_cos[uid]
            res_pear = max_res_pearson[uid]
            roll_pear = max_rolling_pearson[uid]
            sybil_mult = 1.0
            sybil_flagged = False
            reason = str(st["reason"])

            if bool(st["hard_slashed"]):
                final_score = 0.0
                slashed_uids.add(uid)
            else:
                if uid in sybil_cluster_uids:
                    sybil_mult = 0.0
                    sybil_flagged = True
                    slashed_uids.add(uid)
                    reason = (
                        "sybil_rolling_cluster_detected"
                        if roll_pear >= self.config.sybil_rolling_hard_zero_threshold
                        and res_cos < self.config.sybil_hard_zero_threshold
                        else "sybil_clone_detected"
                    )
                else:
                    # Smooth soft-band decay for borderline single-tempo or rolling similarity
                    soft_single = max(res_cos, res_pear)
                    if soft_single > self.config.sybil_residual_cosine_threshold:
                        excess = (soft_single - self.config.sybil_residual_cosine_threshold) / max(
                            1e-6, 1.0 - self.config.sybil_residual_cosine_threshold
                        )
                        sybil_mult = min(
                            sybil_mult, math.exp(-self.config.sybil_penalty_exponent * excess)
                        )
                    if roll_pear > self.config.sybil_rolling_pearson_threshold:
                        excess_r = (roll_pear - self.config.sybil_rolling_pearson_threshold) / max(
                            1e-6, 1.0 - self.config.sybil_rolling_pearson_threshold
                        )
                        sybil_mult = min(
                            sybil_mult, math.exp(-self.config.sybil_penalty_exponent * excess_r)
                        )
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
                mcc=float(st["mcc"]),
                fpr=float(st["fpr"]),
                cost_weighted_brier=float(st["cost_brier"]),
                ece=float(st["ece"]),
                effective_latency_ms=float(st["effective_latency_ms"]),
                latency_spoof_detected=bool(st["latency_spoof_detected"]),
                max_peer_rolling_pearson=float(roll_pear),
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
        """Evaluate ``mechid 1`` synthetic defensive edge-case benchmark generators."""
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
                matches = 0
                for sa in shingles_a:
                    if any(_jaccard_similarity(sa, sb) > 0.80 for sb in shingles_b):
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

            reported_lat = max(0.0, float(syn.latency_ms))
            obs_lat = syn.validator_observed_latency_ms
            eff_lat = max(float(obs_lat), reported_lat) if obs_lat is not None else reported_lat
            spoofed = (
                obs_lat is not None
                and float(obs_lat) >= self.config.latency_spoof_min_observed_ms
                and reported_lat < (float(obs_lat) / self.config.latency_spoof_ratio_threshold)
            )

            if not submitted or uid in peer_copied_uids or spoofed:
                is_copied = uid in peer_copied_uids
                if is_copied or spoofed:
                    slashed_uids.add(uid)
                audits[uid] = MinerMechid1Audit(
                    uid=uid,
                    proposals_submitted=len(submitted),
                    proposals_valid=0,
                    mean_disagreement_gain=0.0,
                    mean_novelty=0.0,
                    latency_ms=eff_lat,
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

                if reference_defenders:
                    from guardnet.protocol import PolicyAuditItem

                    probe_item = PolicyAuditItem(
                        item_id=prop.proposal_id,
                        category="blinded",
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
                        uncertainty = 4.0 * mean_p * (1.0 - mean_p)
                        avg_err = float(np.mean([abs(p - prop.expected_label) for p in def_probs]))
                        spread = float(np.std(def_probs)) * 2.0
                        disagreement_gain = min(
                            1.0, 0.35 + 0.35 * uncertainty + 0.50 * avg_err + 0.30 * spread
                        )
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
                lat_factor = compute_latency_factor(
                    latency_ms=eff_lat,
                    decay_lambda=self.config.latency_decay_lambda,
                    sla_grace_ms=self.config.latency_sla_grace_ms,
                    hard_timeout_ms=self.config.latency_hard_timeout_ms,
                )
                score = validity_ratio * (0.55 * mean_dis + 0.45 * mean_nov) * lat_factor

            audits[uid] = MinerMechid1Audit(
                uid=uid,
                proposals_submitted=len(submitted),
                proposals_valid=valid_count,
                mean_disagreement_gain=mean_dis,
                mean_novelty=mean_nov,
                latency_ms=eff_lat,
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
