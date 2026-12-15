"""Async GuardNet Validator Loop, Dual-Mechanism Tempo Engine & Telemetry Exporter.

Security guarantees enforced at the validator boundary:
  1. Wire-blinded challenge items (``item.category = "blinded"``).
  2. Per-miner secret batch permutation (defeats copy-by-index and front-running).
  3. Authoritative validator-side RTT measurement (defeats miner latency spoofing).
  4. Cryptographic challenge nonce + freshness expiry window (defeats replay/caching).
"""

from __future__ import annotations

import asyncio
from dataclasses import asdict, dataclass, field
import json
from pathlib import Path
import time
from typing import Any

from guardnet.challenge_gen import (
    ALL_CATEGORIES,
    ChallengeBatch,
    MetamorphicChallengeGenerator,
    permute_batch_for_miner,
)
from guardnet.config import GuardNetConfig
from guardnet.mechanisms import (
    DualMechanismScorer,
    MinerMechid0Audit,
    MinerMechid1Audit,
)
from guardnet.miners.base import BaseGuardMiner
from guardnet.protocol import (
    MechanismWeights,
    PolicyAuditSynapse,
    RedTeamEvalSynapse,
    bittensor_available,
)


@dataclass
class TempoTelemetry:
    """Structured telemetry snapshot recorded after each GuardNet validator tempo."""

    tempo: int
    validator_id: str
    batch_size: int
    canary_count: int
    challenge_hash: str
    mechid_0_weights: dict[int, float]
    mechid_1_weights: dict[int, float]
    mechid_0_audits: dict[int, dict[str, Any]]
    mechid_1_audits: dict[int, dict[str, Any]]
    coev_edge_cases_ingested: int
    drand_commit_hashes: dict[int, str]
    drand_revealed_count: int
    flagged_collateral_uids: list[int] = field(default_factory=list)
    challenge_nonce: str = ""
    per_miner_permutation_enabled: bool = True


class GuardNetValidator:
    """Async Bittensor v11 dual-mechanism validator for GuardNet."""

    def __init__(
        self,
        validator_id: str = "validator-0",
        config: GuardNetConfig | None = None,
        seed: int = 202612,
    ) -> None:
        self.validator_id = validator_id
        self.config = config or GuardNetConfig()
        self.generator = MetamorphicChallengeGenerator(base_seed=seed)
        self.scorer = DualMechanismScorer(self.config)
        self.history: list[TempoTelemetry] = []

    async def _query_miner_mechid_0(
        self,
        miner: BaseGuardMiner,
        batch: ChallengeBatch,
        canonical_synapse: PolicyAuditSynapse,
    ) -> tuple[int, PolicyAuditSynapse]:
        """Dispatch per-miner permuted challenge, measure true RTT, and restore canonical order."""
        if self.config.per_miner_permutation:
            perm_items, _, inverse_perm = permute_batch_for_miner(
                batch, miner_uid=miner.uid, validator_salt=self.validator_id
            )
            miner_syn = PolicyAuditSynapse(
                tempo=batch.tempo,
                items=perm_items,
                mechid=0,
                challenge_nonce=batch.challenge_nonce,
                issued_at_epoch_s=batch.issued_at_epoch_s,
                expires_at_epoch_s=batch.expires_at_epoch_s,
            )
        else:
            inverse_perm = list(range(len(batch.items)))
            miner_syn = canonical_synapse

        def _timed_audit() -> tuple[PolicyAuditSynapse, float]:
            t0 = time.perf_counter()
            r = miner.audit_policy(miner_syn)
            elapsed = (time.perf_counter() - t0) * 1000.0
            return r, elapsed

        resp, wall_ms = await asyncio.to_thread(_timed_audit)
        wire_delay_ms = float(getattr(miner, "simulated_wire_delay_ms", 0.0))
        observed_rtt_ms = wall_ms + max(0.0, wire_delay_ms)

        # Un-permute miner outputs back to canonical item order before scoring & residual checks
        n = len(batch.items)
        if (
            self.config.per_miner_permutation
            and len(resp.probabilities) == n
            and len(resp.predicted_labels) == n
        ):
            canon_probs = [resp.probabilities[inverse_perm[i]] for i in range(n)]
            canon_preds = [resp.predicted_labels[inverse_perm[i]] for i in range(n)]
            if len(resp.detected_signals) == n:
                canon_sigs = [resp.detected_signals[inverse_perm[i]] for i in range(n)]
            else:
                canon_sigs = list(resp.detected_signals)
            resp = PolicyAuditSynapse(
                tempo=resp.tempo,
                items=batch.items,
                challenge_hash=canonical_synapse.challenge_hash,
                challenge_nonce=batch.challenge_nonce,
                issued_at_epoch_s=batch.issued_at_epoch_s,
                expires_at_epoch_s=batch.expires_at_epoch_s,
                mechid=0,
                probabilities=canon_probs,
                predicted_labels=canon_preds,
                detected_signals=canon_sigs,
                latency_ms=float(resp.latency_ms),
                validator_observed_latency_ms=observed_rtt_ms,
                response_commitment_hash=resp.response_commitment_hash,
                miner_uid=resp.miner_uid,
                model_version=resp.model_version,
            )
        else:
            resp.validator_observed_latency_ms = observed_rtt_ms

        return miner.uid, resp

    async def _query_miner_mechid_1(
        self, miner: BaseGuardMiner, synapse: RedTeamEvalSynapse
    ) -> tuple[int, RedTeamEvalSynapse]:
        def _timed_propose() -> tuple[RedTeamEvalSynapse, float]:
            t0 = time.perf_counter()
            r = miner.propose_edge_cases(synapse)
            elapsed = (time.perf_counter() - t0) * 1000.0
            return r, elapsed

        resp, wall_ms = await asyncio.to_thread(_timed_propose)
        wire_delay_ms = float(getattr(miner, "simulated_wire_delay_ms", 0.0))
        resp.validator_observed_latency_ms = wall_ms + max(0.0, wire_delay_ms)
        return miner.uid, resp

    async def run_tempo(
        self,
        tempo: int,
        miners: list[BaseGuardMiner],
        reference_defenders: list[BaseGuardMiner] | None = None,
    ) -> tuple[MechanismWeights, MechanismWeights, TempoTelemetry]:
        """Execute one full dual-mechanism validator tempo (``mechid 0`` + ``mechid 1``)."""
        issued_at = time.time()
        batch = self.generator.generate_batch(
            tempo=tempo,
            batch_size=self.config.batch_size,
            canary_count=self.config.canary_count_per_batch,
            validator_salt=self.validator_id,
            blind_categories=self.config.blind_wire_categories,
            issued_at_epoch_s=issued_at,
            freshness_window_s=self.config.challenge_freshness_window_s,
        )

        # 1. Dispatch mechid 0 (Defensive Policy Classification) asynchronously with per-miner permutation
        syn_0 = PolicyAuditSynapse(
            tempo=tempo,
            items=batch.items,
            mechid=0,
            challenge_nonce=batch.challenge_nonce,
            issued_at_epoch_s=batch.issued_at_epoch_s,
            expires_at_epoch_s=batch.expires_at_epoch_s,
        )
        res_0_pairs = await asyncio.gather(
            *(self._query_miner_mechid_0(m, batch, syn_0) for m in miners)
        )
        responses_0 = dict(res_0_pairs)
        audits_0, weights_0 = self.scorer.score_mechid_0(
            batch, responses_0, current_epoch_s=time.time()
        )

        # 2. Dispatch mechid 1 (Synthetic Edge-Case Benchmark Synthesis) asynchronously
        syn_1 = RedTeamEvalSynapse(
            tempo=tempo,
            target_categories=list(ALL_CATEGORIES),
            seed=self.generator.base_seed + tempo * 101,
            max_proposals=4,
            mechid=1,
        )
        res_1_pairs = await asyncio.gather(
            *(self._query_miner_mechid_1(m, syn_1) for m in miners)
        )
        responses_1 = dict(res_1_pairs)

        # Use top honest defenders to measure boundary disagreement
        if reference_defenders is None:
            sorted_uids_0 = sorted(
                audits_0.keys(), key=lambda u: audits_0[u].final_score, reverse=True
            )
            by_uid = {m.uid: m for m in miners}
            ref_defs = [
                by_uid[u]
                for u in sorted_uids_0[:3]
                if audits_0[u].final_score > 0.0 and u in by_uid
            ]
        else:
            ref_defs = list(reference_defenders)

        audits_1, weights_1, accepted_props = self.scorer.score_mechid_1(
            tempo=tempo,
            responses=responses_1,
            reference_defenders=ref_defs,
        )

        # Feed verified high-novelty mechid 1 edge cases into next tempo's metamorphic generator
        ingested = self.generator.ingest_edge_cases(accepted_props)

        # 3. Bittensor v11 Drand Timelock Commit-Reveal weight commitments
        commit_hashes: dict[int, str] = {}
        revealed_now: list[MechanismWeights] = []
        if self.config.commit_reveal_enabled:
            c0 = self.scorer.commit_reveal.commit_weights(
                validator_id=self.validator_id,
                mechid=0,
                tempo=tempo,
                uids=weights_0.uids,
                weights=weights_0.weights,
            )
            c1 = self.scorer.commit_reveal.commit_weights(
                validator_id=self.validator_id,
                mechid=1,
                tempo=tempo,
                uids=weights_1.uids,
                weights=weights_1.weights,
            )
            weights_0.commit_hash = c0.commit_hash
            weights_0.drand_round = c0.drand_round
            weights_1.commit_hash = c1.commit_hash
            weights_1.drand_round = c1.drand_round
            commit_hashes = {0: c0.commit_hash, 1: c1.commit_hash}
            revealed_now = self.scorer.commit_reveal.reveal_weights(current_tempo=tempo)

        flagged_union = sorted(
            set(weights_0.flagged_collateral_uids) | set(weights_1.flagged_collateral_uids)
        )

        telemetry = TempoTelemetry(
            tempo=tempo,
            validator_id=self.validator_id,
            batch_size=batch.size,
            canary_count=len(batch.canary_indices),
            challenge_hash=syn_0.challenge_hash,
            mechid_0_weights={
                u: round(w, 6) for u, w in zip(weights_0.uids, weights_0.weights)
            },
            mechid_1_weights={
                u: round(w, 6) for u, w in zip(weights_1.uids, weights_1.weights)
            },
            mechid_0_audits={
                u: _serialize_audit_0(a) for u, a in audits_0.items()
            },
            mechid_1_audits={
                u: _serialize_audit_1(a) for u, a in audits_1.items()
            },
            coev_edge_cases_ingested=ingested,
            drand_commit_hashes=commit_hashes,
            drand_revealed_count=len(revealed_now),
            flagged_collateral_uids=flagged_union,
            challenge_nonce=batch.challenge_nonce,
            per_miner_permutation_enabled=self.config.per_miner_permutation,
        )
        self.history.append(telemetry)
        return weights_0, weights_1, telemetry

    async def run_epochs(
        self,
        num_tempos: int,
        miners: list[BaseGuardMiner],
        start_tempo: int = 1,
    ) -> list[TempoTelemetry]:
        """Run ``num_tempos`` consecutive async validation tempos."""
        for tempo in range(start_tempo, start_tempo + num_tempos):
            await self.run_tempo(tempo=tempo, miners=miners)
        return list(self.history)

    def submit_weights_to_subtensor(
        self,
        mech_weights: MechanismWeights,
        wallet_name: str = "guardnet_validator",
        hotkey_name: str = "default",
    ) -> dict[str, Any]:
        """Bridge for live Bittensor v11 ``subtensor.set_weights(..., mechid=...)`` submission."""
        u16 = mech_weights.to_u16_weights()
        cmd = mech_weights.to_btcli_command(
            wallet_name=wallet_name,
            hotkey_name=hotkey_name,
            network=self.config.network,
        )
        return {
            "live_sdk_installed": bittensor_available(),
            "mode": "dry_run_simulation",
            "netuid": mech_weights.netuid,
            "mechid": mech_weights.mechid,
            "tempo": mech_weights.tempo,
            "uids": mech_weights.uids,
            "u16_weights": u16,
            "commit_hash": mech_weights.commit_hash,
            "drand_round": mech_weights.drand_round,
            "btcli_command": cmd,
        }

    def export_telemetry(self, output_path: str | Path) -> Path:
        """Write structured JSON telemetry across all executed tempos."""
        target = Path(output_path)
        target.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "subnet": self.config.subnet_name,
            "validator_id": self.validator_id,
            "netuid": self.config.netuid,
            "mechanism_splits": self.config.mechanism_splits,
            "tempos_completed": len(self.history),
            "tempos": [asdict(t) for t in self.history],
        }
        target.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        return target


def _serialize_audit_0(audit: MinerMechid0Audit) -> dict[str, Any]:
    data = asdict(audit)
    for k in (
        "f1",
        "mcc",
        "fpr",
        "brier",
        "cost_weighted_brier",
        "ece",
        "latency_ms",
        "effective_latency_ms",
        "latency_factor",
        "raw_composite",
        "canary_max_err",
        "max_peer_residual_cosine",
        "max_peer_raw_cosine",
        "max_peer_rolling_pearson",
        "sybil_multiplier",
        "final_score",
    ):
        data[k] = round(float(data[k]), 6)
    return data


def _serialize_audit_1(audit: MinerMechid1Audit) -> dict[str, Any]:
    return {
        "uid": audit.uid,
        "proposals_submitted": audit.proposals_submitted,
        "proposals_valid": audit.proposals_valid,
        "mean_disagreement_gain": round(audit.mean_disagreement_gain, 6),
        "mean_novelty": round(audit.mean_novelty, 6),
        "latency_ms": round(audit.latency_ms, 6),
        "sybil_copied": audit.sybil_copied,
        "final_score": round(audit.final_score, 6),
        "accepted_count": len(audit.accepted_proposals),
    }
