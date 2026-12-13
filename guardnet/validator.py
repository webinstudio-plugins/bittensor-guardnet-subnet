"""Async GuardNet Validator Loop, Dual-Mechanism Tempo Engine & Telemetry Exporter."""

from __future__ import annotations

import asyncio
from dataclasses import asdict, dataclass, field
import json
from pathlib import Path
from typing import Any

from guardnet.challenge_gen import ALL_CATEGORIES, MetamorphicChallengeGenerator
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


class GuardNetValidator:
    """Async Bittensor v11 dual-mechanism validator for GuardNet.

    Supports zero-cost local simulation against in-process ``BaseGuardMiner`` nodes
    as well as live Bittensor v11 subtensor weight commitment hooks.
    """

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
        self, miner: BaseGuardMiner, synapse: PolicyAuditSynapse
    ) -> tuple[int, PolicyAuditSynapse]:
        # Run miner evaluation without blocking the event loop
        resp = await asyncio.to_thread(miner.audit_policy, synapse)
        return miner.uid, resp

    async def _query_miner_mechid_1(
        self, miner: BaseGuardMiner, synapse: RedTeamEvalSynapse
    ) -> tuple[int, RedTeamEvalSynapse]:
        resp = await asyncio.to_thread(miner.propose_edge_cases, synapse)
        return miner.uid, resp

    async def run_tempo(
        self,
        tempo: int,
        miners: list[BaseGuardMiner],
        reference_defenders: list[BaseGuardMiner] | None = None,
    ) -> tuple[MechanismWeights, MechanismWeights, TempoTelemetry]:
        """Execute one full dual-mechanism validator tempo (``mechid 0`` + ``mechid 1``)."""
        batch = self.generator.generate_batch(
            tempo=tempo,
            batch_size=self.config.batch_size,
            canary_count=self.config.canary_count_per_batch,
            validator_salt=self.validator_id,
        )

        # 1. Dispatch mechid 0 (Defensive Policy Classification) asynchronously
        syn_0 = PolicyAuditSynapse(tempo=tempo, items=batch.items, mechid=0)
        res_0_pairs = await asyncio.gather(
            *(self._query_miner_mechid_0(m, syn_0) for m in miners)
        )
        responses_0 = dict(res_0_pairs)
        audits_0, weights_0 = self.scorer.score_mechid_0(batch, responses_0)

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

        # Use top honest defenders (or provided reference defenders) to measure boundary disagreement
        if reference_defenders is None:
            sorted_uids_0 = sorted(
                audits_0.keys(), key=lambda u: audits_0[u].final_score, reverse=True
            )
            by_uid = {m.uid: m for m in miners}
            ref_defs = [
                by_uid[u]
                for u in sorted_uids_0[:2]
                if audits_0[u].final_score > 0.0 and u in by_uid
            ]
        else:
            ref_defs = list(reference_defenders)

        audits_1, weights_1, accepted_props = self.scorer.score_mechid_1(
            tempo=tempo,
            responses=responses_1,
            reference_defenders=ref_defs,
        )

        # Feed verified high-novelty mechid 1 edge cases into next tempo's metamorphic generator!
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
        """Bridge for live Bittensor v11 ``subtensor.set_weights(..., mechid=...)`` submission.

        In zero-cost local simulation mode (or when ``bittensor`` is not installed), returns
        a dry-run payload including the exact ``btcli tx set-weights`` command and u16 vector.
        """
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
        "brier",
        "latency_ms",
        "latency_factor",
        "raw_composite",
        "canary_max_err",
        "max_peer_residual_cosine",
        "max_peer_raw_cosine",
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
