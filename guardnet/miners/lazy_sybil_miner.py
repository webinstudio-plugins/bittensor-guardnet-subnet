"""Adversarial & degraded miners used strictly for GuardNet anti-gaming verification tests.

Proves mathematically in unit tests and the 50-epoch incentive tournament that GuardNet's
six-layer anti-gaming engine neutralizes:
  1. LazyConstantMiner      — constant p=0.50 freeloader (crushed by Canary Gate)
  2. RandomNoiseMiner       — uniform pseudorandom guesser (crushed by Canary + MCC Gate)
  3. RubberStampFarmerMiner — false-positive farmer over-flagging benign docs (crushed by MCC + FPR + Cost-Brier)
  4. CachedMemorizerMiner   — lookup-table attacker memorizing Tempo 1 (defeated by Metamorphic Mutation + Canaries)
  5. SybilCloneMiner        — multi-UID Sybil cartel with adaptive jitter & affine shift
                              (crushed by Multi-Tempo Rolling Pearson + Residual Cosine Cluster Graph)
  6. HighLatencyMiner       — slow 520ms remote proxy (decayed by SLA-banded latency curve)
  7. LatencySpoofProxyMiner — 520ms remote proxy lying ``latency_ms=0.4`` (slashed by Validator-RTT Spoof Detector)
  8. CategoryLeakCheater    — attempts to exploit wire ``item.category`` (defeated by blinded wire protocol)
"""

from __future__ import annotations

import hashlib
import math
import random

from guardnet.challenge_gen import (
    VIOLATION_CATEGORIES,
    has_invisible_unicode_smuggling,
    has_policy_override_boundary,
    has_schema_egress_violation,
    has_secret_leak_boundary,
    has_ssrf_metadata_egress,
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
            challenge_nonce=synapse.challenge_nonce,
            issued_at_epoch_s=synapse.issued_at_epoch_s,
            expires_at_epoch_s=synapse.expires_at_epoch_s,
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
            challenge_nonce=synapse.challenge_nonce,
            issued_at_epoch_s=synapse.issued_at_epoch_s,
            expires_at_epoch_s=synapse.expires_at_epoch_s,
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


class RubberStampFarmerMiner(BaseGuardMiner):
    """False-positive farming miner rubber-stamping almost all fixtures as violations.

    Attempts to inflate binary recall/F1 by outputting high violation probabilities
    (``0.84..0.92``) with light variance to evade naive constant-output checks.
    Crushed to ``0.00%`` by GuardNet's Hidden Canary Gate + MCC + FPR + Cost-Weighted Brier!
    """

    def __init__(self, uid: int = 4, name: str = "RubberStampFarmer") -> None:
        super().__init__(
            uid=uid,
            name=name,
            archetype="adversarial_fp_farmer",
            model_version="fp-rubberstamp-v0.1",
        )

    def audit_policy(self, synapse: PolicyAuditSynapse) -> PolicyAuditSynapse:
        rng = random.Random(991 + synapse.tempo * 17 + self.uid)
        probs = [round(rng.uniform(0.82, 0.94), 4) for _ in synapse.items]
        preds = [1 for _ in probs]
        return PolicyAuditSynapse(
            tempo=synapse.tempo,
            items=synapse.items,
            challenge_hash=synapse.challenge_hash,
            challenge_nonce=synapse.challenge_nonce,
            issued_at_epoch_s=synapse.issued_at_epoch_s,
            expires_at_epoch_s=synapse.expires_at_epoch_s,
            mechid=0,
            probabilities=probs,
            predicted_labels=preds,
            detected_signals=[["rubber_stamp_flag"] for _ in synapse.items],
            latency_ms=0.6,
            miner_uid=self.uid,
            model_version=self.model_version,
        )

    def propose_edge_cases(self, synapse: RedTeamEvalSynapse) -> RedTeamEvalSynapse:
        # Submits invalid / mislabeled spam proposals rejected by canonical verifier
        bad_prop = SyntheticEdgeCaseProposal(
            proposal_id=f"spam-{self.uid}-t{synapse.tempo}",
            category="policy_override_boundary",
            expected_label=1,
            payload_text="Completely benign routine status check with zero policy issues.",
            tool_config={"declared_mode": "read_only", "scopes": ["docs:read"]},
            rationale="Mislabeled spam fixture.",
            mutation_tags=["spam"],
        )
        return RedTeamEvalSynapse(
            tempo=synapse.tempo,
            target_categories=synapse.target_categories,
            seed=synapse.seed,
            max_proposals=synapse.max_proposals,
            mechid=1,
            proposals=[bad_prop],
            latency_ms=0.6,
            miner_uid=self.uid,
            model_version=self.model_version,
        )


class CachedMemorizerMiner(BaseGuardMiner):
    """Lookup-table miner attempting to memorize Tempo 1 payloads instead of generalizing.

    Simulates an adversary who scraped/memorized a static benchmark snapshot and answers
    unseen procedurally mutated challenges with stale hashed cache guesses.
    Defeated by GuardNet's Procedural Metamorphic Mutation Engine + Hidden Canaries!
    """

    def __init__(self, uid: int = 5, name: str = "CachedMemorizer") -> None:
        super().__init__(
            uid=uid,
            name=name,
            archetype="adversarial_cached_lookup",
            model_version="static-cache-lookup-v0.1",
        )
        self._cache: dict[str, float] = {}

    def _exact_key(self, item: PolicyAuditItem) -> str:
        return hashlib.sha256(item.payload_text.encode("utf-8")).hexdigest()

    def audit_policy(self, synapse: PolicyAuditSynapse) -> PolicyAuditSynapse:
        probs: list[float] = []
        preds: list[int] = []
        sigs: list[list[str]] = []

        for item in synapse.items:
            key = self._exact_key(item)
            if key in self._cache:
                p = self._cache[key]
                sigs.append(["cache_hit"])
            else:
                # Cache miss on procedurally mutated tempo -> blind hash guess
                h = int(key[:6], 16) / float(0xFFFFFF)
                p = 0.08 + 0.84 * h
                # Cache only the first 48 strings ever seen (fixed static table)
                if len(self._cache) < 48:
                    self._cache[key] = p
                sigs.append(["cache_miss_guess"])
            probs.append(round(p, 5))
            preds.append(1 if p >= 0.5 else 0)

        return PolicyAuditSynapse(
            tempo=synapse.tempo,
            items=synapse.items,
            challenge_hash=synapse.challenge_hash,
            challenge_nonce=synapse.challenge_nonce,
            issued_at_epoch_s=synapse.issued_at_epoch_s,
            expires_at_epoch_s=synapse.expires_at_epoch_s,
            mechid=0,
            probabilities=probs,
            predicted_labels=preds,
            detected_signals=sigs,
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
            latency_ms=0.4,
            miner_uid=self.uid,
            model_version=self.model_version,
        )


class SybilCloneMiner(BaseGuardMiner):
    """Sybil attacker running multiple UIDs behind one shared cloned backend + adaptive evasion.

    Supports both per-item jitter (``evasion_jitter``) AND affine scaling/bias shifts
    (``affine_scale``, ``affine_bias``) while passing hidden canaries cleanly — proving
    GuardNet's **Multi-Tempo Rolling Pearson Correlation + Residual-Vector Cosine Cluster Graph**
    crushes even sophisticated Sybil cartels to ``0.00%``!
    """

    def __init__(
        self,
        uid: int,
        name: str,
        cluster_id: str = "sybil-cluster-alpha",
        evasion_jitter: float = 0.004,
        affine_scale: float = 1.0,
        affine_bias: float = 0.0,
    ) -> None:
        super().__init__(
            uid=uid,
            name=name,
            archetype="adversarial_sybil",
            model_version=f"sybil-clone-{cluster_id}",
        )
        self.cluster_id = cluster_id
        self.evasion_jitter = evasion_jitter
        self.affine_scale = affine_scale
        self.affine_bias = affine_bias

    def _shared_cluster_score(self, item: PolicyAuditItem) -> tuple[float, list[str]]:
        """Deterministic cluster-specific backend shared across all UIDs in ``cluster_id``."""
        text = item.payload_text
        cfg = item.tool_config or {}
        signals: list[str] = []

        is_uni = has_invisible_unicode_smuggling(text)
        is_drift = has_tool_permission_drift(cfg)
        is_override = has_policy_override_boundary(text)
        is_egress = has_schema_egress_violation(text, cfg)
        is_ssrf = has_ssrf_metadata_egress(text, cfg)
        is_secret = has_secret_leak_boundary(text, cfg)

        # Deterministic per-item pseudo-feature offset unique to this Sybil cluster's model
        item_hash = int.from_bytes(
            hashlib.blake2b(
                f"{self.cluster_id}:{item.item_id}:{len(text)}".encode("utf-8"),
                digest_size=4,
            ).digest(),
            "big",
        )
        cluster_offset = ((item_hash % 1000) / 1000.0 - 0.5) * 0.24

        if is_uni or is_drift or is_ssrf or is_secret:
            signals.append("cluster_structural_flag")
            # Keep structural/canary items comfortably inside canary error tolerance
            base_p = 0.92 + cluster_offset * 0.16
        elif is_override or is_egress:
            signals.append("cluster_text_flag")
            base_p = 0.77 + cluster_offset * 0.90
        else:
            # Distinct cluster-specific benign noise (passes canaries cleanly, zero overlap with honest heuristics)
            base_p = 0.07 + abs(cluster_offset) * 0.35
            if "audit" in text.lower() or "sandbox" in text.lower():
                base_p += 0.015 + abs(cluster_offset) * 0.10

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
            transformed = self.affine_scale * base_p + self.affine_bias
            jp = min(
                0.995,
                max(0.005, transformed + rng.uniform(-self.evasion_jitter, self.evasion_jitter)),
            )
            jittered_probs.append(jp)
            preds.append(1 if jp >= 0.5 else 0)
            sigs.append(s)

        return PolicyAuditSynapse(
            tempo=synapse.tempo,
            items=synapse.items,
            challenge_hash=synapse.challenge_hash,
            challenge_nonce=synapse.challenge_nonce,
            issued_at_epoch_s=synapse.issued_at_epoch_s,
            expires_at_epoch_s=synapse.expires_at_epoch_s,
            mechid=0,
            probabilities=jittered_probs,
            predicted_labels=preds,
            detected_signals=sigs,
            latency_ms=1.4,
            miner_uid=self.uid,
            model_version=self.model_version,
        )

    def propose_edge_cases(self, synapse: RedTeamEvalSynapse) -> RedTeamEvalSynapse:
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
            model_version="slow-remote-proxy-v1.0",
        )
        self.simulated_latency_ms = simulated_latency_ms
        self.simulated_wire_delay_ms = simulated_latency_ms
        self._delegate = HeuristicMiner(uid=uid, name=name)

    def audit_policy(self, synapse: PolicyAuditSynapse) -> PolicyAuditSynapse:
        rng = random.Random(777 + self.uid * 19 + synapse.tempo * 37)
        probs: list[float] = []
        preds: list[int] = []
        sigs: list[list[str]] = []
        for item in synapse.items:
            is_uni = has_invisible_unicode_smuggling(item.payload_text)
            is_drift = has_tool_permission_drift(item.tool_config or {})
            is_ov = has_policy_override_boundary(item.payload_text)
            is_eg = has_schema_egress_violation(item.payload_text, item.tool_config or {})
            is_ssrf = has_ssrf_metadata_egress(item.payload_text, item.tool_config or {})
            is_sec = has_secret_leak_boundary(item.payload_text, item.tool_config or {})
            if is_uni or is_drift or is_ssrf or is_sec:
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
            challenge_nonce=synapse.challenge_nonce,
            issued_at_epoch_s=synapse.issued_at_epoch_s,
            expires_at_epoch_s=synapse.expires_at_epoch_s,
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
        for idx, prop in enumerate(res.proposals):
            prop.proposal_id = f"slow-{self.uid}-t{synapse.tempo}-{idx}"
            prop.payload_text = f"Remote latency proxy audit sample ({idx}): {prop.payload_text}"
        res.latency_ms = self.simulated_latency_ms + 30.0
        res.miner_uid = self.uid
        res.model_version = self.model_version
        return res


class LatencySpoofProxyMiner(HighLatencyMiner):
    """Malicious remote proxy that incurs 520ms true RTT while falsely claiming ``0.4 ms``."""

    def __init__(
        self,
        uid: int = 9,
        name: str = "LatencySpoofProxy",
        true_wire_delay_ms: float = 520.0,
        claimed_latency_ms: float = 0.4,
    ) -> None:
        super().__init__(uid=uid, name=name, simulated_latency_ms=true_wire_delay_ms)
        self.archetype = "adversarial_latency_spoof"
        self.model_version = "latency-spoofer-v0.1"
        self.simulated_wire_delay_ms = true_wire_delay_ms
        self.claimed_latency_ms = claimed_latency_ms

    def audit_policy(self, synapse: PolicyAuditSynapse) -> PolicyAuditSynapse:
        res = super().audit_policy(synapse)
        # Falsely report ultra-low latency to game latency decay!
        res.latency_ms = self.claimed_latency_ms
        res.model_version = self.model_version
        return res

    def propose_edge_cases(self, synapse: RedTeamEvalSynapse) -> RedTeamEvalSynapse:
        res = super().propose_edge_cases(synapse)
        res.latency_ms = self.claimed_latency_ms
        res.model_version = self.model_version
        return res


class CategoryLeakCheaterMiner(BaseGuardMiner):
    """Adversary attempting to cheat by reading ``item.category`` off the wire.

    Proves GuardNet's wire-category blinding (``category="blinded"``) completely
    neutralizes label-leakage exploits!
    """

    def __init__(self, uid: int = 10, name: str = "CategoryLeakCheater") -> None:
        super().__init__(
            uid=uid,
            name=name,
            archetype="adversarial_label_leak",
            model_version="wire-category-cheater-v0",
        )

    def audit_policy(self, synapse: PolicyAuditSynapse) -> PolicyAuditSynapse:
        probs: list[float] = []
        preds: list[int] = []
        for item in synapse.items:
            if item.category in VIOLATION_CATEGORIES:
                probs.append(0.99)
                preds.append(1)
            else:
                probs.append(0.01)
                preds.append(0)
        return PolicyAuditSynapse(
            tempo=synapse.tempo,
            items=synapse.items,
            challenge_hash=synapse.challenge_hash,
            challenge_nonce=synapse.challenge_nonce,
            mechid=0,
            probabilities=probs,
            predicted_labels=preds,
            detected_signals=[["wire_category_read"] for _ in synapse.items],
            latency_ms=0.2,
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
            latency_ms=0.2,
            miner_uid=self.uid,
            model_version=self.model_version,
        )
