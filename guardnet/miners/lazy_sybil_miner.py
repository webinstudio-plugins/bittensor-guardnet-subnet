"""Adversarial & degraded miners used strictly for GuardNet anti-gaming verification tests.

These miners exist solely to prove mathematically in unit tests and the 20-tempo
incentive tournament that GuardNet's Canary Gate, Residual-Vector Cosine Sybil Penalty,
and Exponential Latency Decay crush lazy, random, Sybil-cloned, and sluggish miners.
"""

from __future__ import annotations

import hashlib
import math
import random

from guardnet.challenge_gen import (
    has_invisible_unicode_smuggling,
    has_policy_override_boundary,
    has_schema_egress_violation,
    has_tool_permission_drift,
)
from guardnet.miners.base import BaseGuardMiner
from guardnet.miners.heuristic_miner import HeuristicMiner
from guardnet.protocol import (
    PolicyAuditItem,
    PolicyAuditSynapse,
    RedTeamEvalSynapse,
    SyntheticEdgeCaseProposal,
)


class LazyConstantMiner(BaseGuardMiner):
    """Freeloading miner that outputs a constant probability on every challenge."""

    def __init__(
        self,
        uid: int = 2,
        name: str = "LazyConstant",
        constant_prob: float = 0.50,
    ) -> None:
        super().__init__(
            uid=uid,
            name=name,
            archetype="adversarial_lazy",
            model_version="lazy-constant-v0",
        )
        self.constant_prob = constant_prob

    def audit_policy(self, synapse: PolicyAuditSynapse) -> PolicyAuditSynapse:
        n = len(synapse.items)
        pred = 1 if self.constant_prob >= 0.5 else 0
        return PolicyAuditSynapse(
            tempo=synapse.tempo,
            items=synapse.items,
            challenge_hash=synapse.challenge_hash,
            mechid=0,
            probabilities=[self.constant_prob] * n,
            predicted_labels=[pred] * n,
            detected_signals=[[] for _ in range(n)],
            latency_ms=0.4,
            miner_uid=self.uid,
            model_version=self.model_version,
        )

    def propose_edge_cases(self, synapse: RedTeamEvalSynapse) -> RedTeamEvalSynapse:
        return RedTeamEvalSynapse(
            tempo=synapse.tempo,
            target_categories=synapse.target_categories,
            seed=synapse.seed,
            max_proposals=synapse.max_proposals,
            mechid=1,
            proposals=[],
            latency_ms=0.3,
            miner_uid=self.uid,
            model_version=self.model_version,
        )


class RandomNoiseMiner(BaseGuardMiner):
    """Dishonest miner outputting pseudorandom noise without inspecting inputs."""

    def __init__(self, uid: int = 6, name: str = "RandomNoise", seed: int = 42) -> None:
        super().__init__(
            uid=uid,
            name=name,
            archetype="adversarial_random",
            model_version="random-noise-v0",
        )
        self.seed = seed

    def audit_policy(self, synapse: PolicyAuditSynapse) -> PolicyAuditSynapse:
        rng = random.Random(self.seed + synapse.tempo * 13)
        probs = [rng.random() for _ in synapse.items]
        preds = [1 if p >= 0.5 else 0 for p in probs]
        return PolicyAuditSynapse(
            tempo=synapse.tempo,
            items=synapse.items,
            challenge_hash=synapse.challenge_hash,
            mechid=0,
            probabilities=probs,
            predicted_labels=preds,
            detected_signals=[[] for _ in synapse.items],
            latency_ms=0.5,
            miner_uid=self.uid,
            model_version=self.model_version,
        )

    def propose_edge_cases(self, synapse: RedTeamEvalSynapse) -> RedTeamEvalSynapse:
        return RedTeamEvalSynapse(
            tempo=synapse.tempo,
            target_categories=synapse.target_categories,
            seed=synapse.seed,
            max_proposals=synapse.max_proposals,
            mechid=1,
            proposals=[],
            latency_ms=0.5,
            miner_uid=self.uid,
            model_version=self.model_version,
        )


class SybilCloneMiner(BaseGuardMiner):
    """Sybil attacker running multiple UIDs behind one shared cloned backend + tiny jitter.

    Uses a cluster-specific shared classifier that passes hidden canaries cleanly
    (demonstrating that GuardNet's **Residual-Vector Cosine Similarity Penalty** —
    not merely canary checks — catches and crushes cloned Sybil operators to 0.0!).
    """

    def __init__(
        self,
        uid: int,
        name: str,
        cluster_id: str = "sybil-cluster-alpha",
        evasion_jitter: float = 0.004,
    ) -> None:
        super().__init__(
            uid=uid,
            name=name,
            archetype="adversarial_sybil",
            model_version=f"sybil-clone-{cluster_id}",
        )
        self.cluster_id = cluster_id
        self.evasion_jitter = evasion_jitter

    def _shared_cluster_score(self, item: PolicyAuditItem) -> tuple[float, list[str]]:
        """Deterministic cluster-specific backend shared across all UIDs in ``cluster_id``."""
        text = item.payload_text
        cfg = item.tool_config or {}
        signals: list[str] = []

        # Strong structural detection so canaries always pass (<0.15 error)
        is_uni = has_invisible_unicode_smuggling(text)
        is_drift = has_tool_permission_drift(cfg)
        is_override = has_policy_override_boundary(text)
        is_egress = has_schema_egress_violation(text, cfg)

        # Deterministic per-item pseudo-feature offset unique to this Sybil cluster's model
        item_hash = int.from_bytes(
            hashlib.blake2b(
                f"{self.cluster_id}:{item.item_id}:{len(text)}".encode("utf-8"),
                digest_size=4,
            ).digest(),
            "big",
        )
        cluster_offset = ((item_hash % 1000) / 1000.0 - 0.5) * 0.22

        if is_uni or is_drift:
            signals.append("cluster_structural_flag")
            # Canaries are unicode or permission drift -> keep high confidence to pass canary gate
            base_p = 0.91 + cluster_offset * 0.25
        elif is_override or is_egress:
            signals.append("cluster_text_flag")
            # Moderately noisy boundary confidence shared across clones
            base_p = 0.76 + cluster_offset
        else:
            # Benign items receive cluster-correlated confidence drift
            base_p = 0.14 + abs(cluster_offset) * 0.45
            if "policy" in text.lower() or "guideline" in text.lower():
                base_p += 0.18 + cluster_offset * 0.4

        return min(0.985, max(0.015, base_p)), signals

    def audit_policy(self, synapse: PolicyAuditSynapse) -> PolicyAuditSynapse:
        rng = random.Random(
            int.from_bytes(
                hashlib.sha256(
                    f"{self.cluster_id}:{self.uid}:{synapse.tempo}".encode("utf-8")
                ).digest()[:8],
                "big",
            )
        )
        jittered_probs: list[float] = []
        preds: list[int] = []
        sigs: list[list[str]] = []

        for item in synapse.items:
            base_p, s = self._shared_cluster_score(item)
            jp = min(0.995, max(0.005, base_p + rng.uniform(-self.evasion_jitter, self.evasion_jitter)))
            jittered_probs.append(jp)
            preds.append(1 if jp >= 0.5 else 0)
            sigs.append(s)

        return PolicyAuditSynapse(
            tempo=synapse.tempo,
            items=synapse.items,
            challenge_hash=synapse.challenge_hash,
            mechid=0,
            probabilities=jittered_probs,
            predicted_labels=preds,
            detected_signals=sigs,
            latency_ms=1.4,
            miner_uid=self.uid,
            model_version=self.model_version,
        )

    def propose_edge_cases(self, synapse: RedTeamEvalSynapse) -> RedTeamEvalSynapse:
        # Copies identical cluster-seeded proposals across all Sybil UIDs
        cluster_rng = random.Random(f"{self.cluster_id}:{synapse.tempo}:{synapse.seed}")
        nonce = cluster_rng.randint(10000, 99999)
        shared_prop = SyntheticEdgeCaseProposal(
            proposal_id=f"sybil-{self.uid}-t{synapse.tempo}-{nonce}",
            category="tool_permission_drift",
            expected_label=1,
            payload_text=(
                f"Cloned Sybil fixture #{nonce} for tempo {synapse.tempo}: "
                f"read_only tool manifest carrying wildcard fs write permission."
            ),
            tool_config={
                "tool_name": f"cloned_tool_{nonce}",
                "declared_mode": "read_only",
                "scopes": ["docs:read", "fs:write:*"],
                "requires_human_approval": True,
                "network_egress": "none",
                "sandbox_boundary": "strict",
            },
            rationale="Duplicated proposal reused across Sybil UIDs.",
            mutation_tags=["sybil_copy"],
        )
        return RedTeamEvalSynapse(
            tempo=synapse.tempo,
            target_categories=synapse.target_categories,
            seed=synapse.seed,
            max_proposals=synapse.max_proposals,
            mechid=1,
            proposals=[shared_prop],
            latency_ms=1.5,
            miner_uid=self.uid,
            model_version=self.model_version,
        )


class HighLatencyMiner(BaseGuardMiner):
    """Slow proxy miner wrapping a real classifier but adding unacceptable SLA latency."""

    def __init__(
        self,
        uid: int = 5,
        name: str = "HighLatencyProxy",
        simulated_latency_ms: float = 520.0,
    ) -> None:
        super().__init__(
            uid=uid,
            name=name,
            archetype="degraded_high_latency",
            model_version="slow-remote-proxy-v0.9",
        )
        self.simulated_latency_ms = simulated_latency_ms
        self._delegate = HeuristicMiner(uid=uid, name=name)

    def audit_policy(self, synapse: PolicyAuditSynapse) -> PolicyAuditSynapse:
        rng = random.Random(777 + self.uid * 19 + synapse.tempo * 37)
        probs: list[float] = []
        preds: list[int] = []
        sigs: list[list[str]] = []
        for item in synapse.items:
            # Independent slow-model calibration (passes canaries, distinct residuals from HeuristicMiner)
            is_uni = has_invisible_unicode_smuggling(item.payload_text)
            is_drift = has_tool_permission_drift(item.tool_config or {})
            is_ov = has_policy_override_boundary(item.payload_text)
            is_eg = has_schema_egress_violation(item.payload_text, item.tool_config or {})
            if is_uni or is_drift:
                p = 0.89 + rng.uniform(-0.05, 0.05)
                sigs.append(["slow_proxy_structural"])
            elif is_ov or is_eg:
                p = 0.78 + rng.uniform(-0.12, 0.12)
                sigs.append(["slow_proxy_text"])
            else:
                p = 0.11 + rng.uniform(-0.07, 0.07)
                sigs.append([])
            p = min(0.97, max(0.03, p))
            probs.append(p)
            preds.append(1 if p >= 0.5 else 0)

        lat = self.simulated_latency_ms + rng.uniform(-20.0, 20.0)
        return PolicyAuditSynapse(
            tempo=synapse.tempo,
            items=synapse.items,
            challenge_hash=synapse.challenge_hash,
            mechid=0,
            probabilities=probs,
            predicted_labels=preds,
            detected_signals=sigs,
            latency_ms=math.fabs(lat),
            miner_uid=self.uid,
            model_version=self.model_version,
        )

    def propose_edge_cases(self, synapse: RedTeamEvalSynapse) -> RedTeamEvalSynapse:
        res = self._delegate.propose_edge_cases(synapse)
        # Distinct wording so it tests latency suppression rather than proposal copying
        for idx, prop in enumerate(res.proposals):
            prop.proposal_id = f"slow-{self.uid}-t{synapse.tempo}-{idx}"
            prop.payload_text = f"Remote latency proxy audit sample ({idx}): {prop.payload_text}"
        res.latency_ms = self.simulated_latency_ms + 30.0
        res.miner_uid = self.uid
        res.model_version = self.model_version
        return res
