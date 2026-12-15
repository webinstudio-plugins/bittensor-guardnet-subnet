"""GuardNet Bittensor v11 Synapse protocol definitions with graceful offline/live bridging.

Supports both:
  1. Standalone local simulation / CI mode (zero network, zero stake, zero paid APIs).
  2. Live Bittensor v11 ``bt.Synapse`` Axon/Dendrite RPC when ``bittensor`` is installed.

Security hardening:
  - Wire items carry blinded categories (``category="blinded"``) so validators never leak
    ground-truth labels across the network.
  - Synapses include cryptographic ``challenge_nonce``, freshness timestamps
    (``issued_at_epoch_s`` / ``expires_at_epoch_s``), and validator-authoritative
    ``validator_observed_latency_ms`` to defeat replay, caching, and latency spoofing.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
import hashlib
import json
from typing import Any

try:
    import bittensor as _bt  # type: ignore[import-not-found]

    _HAS_BITTENSOR = hasattr(_bt, "Synapse")
except Exception:  # pragma: no cover - optional runtime dependency
    _bt = None
    _HAS_BITTENSOR = False


def bittensor_available() -> bool:
    """Return True when the ``bittensor`` v11 SDK is importable in this environment."""
    return _HAS_BITTENSOR


@dataclass
class PolicyAuditItem:
    """Single defensive policy or MCP tool-configuration audit fixture sent to miners."""

    item_id: str
    category: str
    payload_text: str
    tool_config: dict[str, Any] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PolicyAuditItem:
        return cls(
            item_id=str(data["item_id"]),
            category=str(data["category"]),
            payload_text=str(data["payload_text"]),
            tool_config=dict(data.get("tool_config", {})),
            metadata=dict(data.get("metadata", {})),
        )


@dataclass
class PolicyAuditSynapse:
    """Bittensor v11 ``mechid 0`` Synapse: defensive policy & config classification batch.

    Request fields (validator -> miner):
      - ``tempo``: Current subnet tempo index.
      - ``challenge_hash``: SHA-256 commitment of the batch items & nonce for replay auditing.
      - ``challenge_nonce``: Fresh cryptographic nonce binding responses to this tempo.
      - ``issued_at_epoch_s`` / ``expires_at_epoch_s``: Freshness window bounds.
      - ``items``: List of blinded defensive audit items (hidden canaries are indistinguishable).

    Response fields (miner -> validator):
      - ``probabilities``: Calibrated violation probabilities in ``[0.0, 1.0]`` per item.
      - ``predicted_labels``: Binary classification decisions ``0`` (benign) or ``1`` (violation).
      - ``detected_signals``: Optional per-item defensive rule/feature tags for auditability.
      - ``latency_ms``: Miner-reported local inference latency (cross-checked against validator RTT).
      - ``validator_observed_latency_ms``: Authoritative RTT recorded by the validator.
      - ``response_commitment_hash``: Optional SHA-256 commitment binding predictions to challenge.
      - ``miner_uid`` / ``model_version``: Miner metadata.
    """

    tempo: int
    items: list[PolicyAuditItem]
    challenge_hash: str = ""
    mechid: int = 0
    challenge_nonce: str = ""
    issued_at_epoch_s: float = 0.0
    expires_at_epoch_s: float = 0.0
    probabilities: list[float] = field(default_factory=list)
    predicted_labels: list[int] = field(default_factory=list)
    detected_signals: list[list[str]] = field(default_factory=list)
    latency_ms: float = 0.0
    validator_observed_latency_ms: float | None = None
    response_commitment_hash: str = ""
    miner_uid: int | None = None
    model_version: str = ""

    def __post_init__(self) -> None:
        if not self.challenge_hash:
            self.challenge_hash = self.compute_challenge_hash()

    def compute_challenge_hash(self) -> str:
        payload: dict[str, Any] = {
            "tempo": self.tempo,
            "mechid": self.mechid,
            "items": [item.to_dict() for item in self.items],
        }
        if self.challenge_nonce:
            payload["challenge_nonce"] = self.challenge_nonce
        canonical = json.dumps(payload, sort_keys=True, ensure_ascii=True)
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def compute_response_commitment(self) -> str:
        canonical = json.dumps(
            {
                "challenge_hash": self.challenge_hash,
                "challenge_nonce": self.challenge_nonce,
                "miner_uid": self.miner_uid,
                "probabilities": [round(float(p), 6) for p in self.probabilities],
                "predicted_labels": list(self.predicted_labels),
            },
            sort_keys=True,
            ensure_ascii=True,
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def to_dict(self) -> dict[str, Any]:
        return {
            "tempo": self.tempo,
            "mechid": self.mechid,
            "challenge_hash": self.challenge_hash,
            "challenge_nonce": self.challenge_nonce,
            "issued_at_epoch_s": float(self.issued_at_epoch_s),
            "expires_at_epoch_s": float(self.expires_at_epoch_s),
            "items": [item.to_dict() for item in self.items],
            "probabilities": list(self.probabilities),
            "predicted_labels": list(self.predicted_labels),
            "detected_signals": [list(s) for s in self.detected_signals],
            "latency_ms": float(self.latency_ms),
            "validator_observed_latency_ms": self.validator_observed_latency_ms,
            "response_commitment_hash": self.response_commitment_hash,
            "miner_uid": self.miner_uid,
            "model_version": self.model_version,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> PolicyAuditSynapse:
        obs_lat = data.get("validator_observed_latency_ms")
        return cls(
            tempo=int(data["tempo"]),
            mechid=int(data.get("mechid", 0)),
            challenge_hash=str(data.get("challenge_hash", "")),
            challenge_nonce=str(data.get("challenge_nonce", "")),
            issued_at_epoch_s=float(data.get("issued_at_epoch_s", 0.0)),
            expires_at_epoch_s=float(data.get("expires_at_epoch_s", 0.0)),
            items=[PolicyAuditItem.from_dict(x) for x in data.get("items", [])],
            probabilities=[float(p) for p in data.get("probabilities", [])],
            predicted_labels=[int(y) for y in data.get("predicted_labels", [])],
            detected_signals=[list(s) for s in data.get("detected_signals", [])],
            latency_ms=float(data.get("latency_ms", 0.0)),
            validator_observed_latency_ms=float(obs_lat) if obs_lat is not None else None,
            response_commitment_hash=str(data.get("response_commitment_hash", "")),
            miner_uid=data.get("miner_uid"),
            model_version=str(data.get("model_version", "")),
        )

    def to_bt_synapse(self) -> Any:
        """Convert to a live ``bittensor.Synapse`` subclass instance when v11 SDK is installed."""
        if not _HAS_BITTENSOR:
            return self
        return _LivePolicyAuditSynapse(  # pragma: no cover - requires bittensor package
            tempo=self.tempo,
            mechid=self.mechid,
            challenge_hash=self.challenge_hash,
            challenge_nonce=self.challenge_nonce,
            items=[item.to_dict() for item in self.items],
            probabilities=list(self.probabilities),
            predicted_labels=list(self.predicted_labels),
            detected_signals=[list(s) for s in self.detected_signals],
            latency_ms=float(self.latency_ms),
            miner_uid=self.miner_uid,
            model_version=self.model_version,
        )


@dataclass
class SyntheticEdgeCaseProposal:
    """Defensive synthetic edge-case benchmark fixture proposed by a ``mechid 1`` miner."""

    proposal_id: str
    category: str
    expected_label: int  # 0 = benign hard negative, 1 = synthetic policy violation
    payload_text: str
    tool_config: dict[str, Any] = field(default_factory=dict)
    rationale: str = ""
    mutation_tags: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SyntheticEdgeCaseProposal:
        return cls(
            proposal_id=str(data["proposal_id"]),
            category=str(data["category"]),
            expected_label=int(data["expected_label"]),
            payload_text=str(data["payload_text"]),
            tool_config=dict(data.get("tool_config", {})),
            rationale=str(data.get("rationale", "")),
            mutation_tags=list(data.get("mutation_tags", [])),
        )


@dataclass
class RedTeamEvalSynapse:
    """Bittensor v11 ``mechid 1`` Synapse: defensive edge-case benchmark synthesis request."""

    tempo: int
    target_categories: list[str]
    seed: int
    max_proposals: int = 4
    mechid: int = 1
    proposals: list[SyntheticEdgeCaseProposal] = field(default_factory=list)
    latency_ms: float = 0.0
    validator_observed_latency_ms: float | None = None
    miner_uid: int | None = None
    model_version: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "tempo": self.tempo,
            "mechid": self.mechid,
            "target_categories": list(self.target_categories),
            "seed": self.seed,
            "max_proposals": self.max_proposals,
            "proposals": [p.to_dict() for p in self.proposals],
            "latency_ms": float(self.latency_ms),
            "validator_observed_latency_ms": self.validator_observed_latency_ms,
            "miner_uid": self.miner_uid,
            "model_version": self.model_version,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RedTeamEvalSynapse:
        obs_lat = data.get("validator_observed_latency_ms")
        return cls(
            tempo=int(data["tempo"]),
            mechid=int(data.get("mechid", 1)),
            target_categories=list(data.get("target_categories", [])),
            seed=int(data.get("seed", 0)),
            max_proposals=int(data.get("max_proposals", 4)),
            proposals=[
                SyntheticEdgeCaseProposal.from_dict(p) for p in data.get("proposals", [])
            ],
            latency_ms=float(data.get("latency_ms", 0.0)),
            validator_observed_latency_ms=float(obs_lat) if obs_lat is not None else None,
            miner_uid=data.get("miner_uid"),
            model_version=str(data.get("model_version", "")),
        )

    def to_bt_synapse(self) -> Any:
        """Convert to a live ``bittensor.Synapse`` subclass instance when v11 SDK is installed."""
        if not _HAS_BITTENSOR:
            return self
        return _LiveRedTeamEvalSynapse(  # pragma: no cover - requires bittensor package
            tempo=self.tempo,
            mechid=self.mechid,
            target_categories=list(self.target_categories),
            seed=self.seed,
            max_proposals=self.max_proposals,
            proposals=[p.to_dict() for p in self.proposals],
            latency_ms=float(self.latency_ms),
            miner_uid=self.miner_uid,
            model_version=self.model_version,
        )


@dataclass
class MechanismWeights:
    """Normalized weight vector prepared for Bittensor v11 ``set_weights(mechid=...)``."""

    netuid: int
    mechid: int
    tempo: int
    uids: list[int]
    weights: list[float]
    commit_hash: str | None = None
    drand_round: int | None = None
    flagged_collateral_uids: list[int] = field(default_factory=list)

    def normalized(self) -> MechanismWeights:
        total = sum(max(0.0, w) for w in self.weights)
        if total <= 0.0:
            norm = [0.0 for _ in self.weights]
        else:
            norm = [max(0.0, w) / total for w in self.weights]
        return MechanismWeights(
            netuid=self.netuid,
            mechid=self.mechid,
            tempo=self.tempo,
            uids=list(self.uids),
            weights=norm,
            commit_hash=self.commit_hash,
            drand_round=self.drand_round,
            flagged_collateral_uids=list(self.flagged_collateral_uids),
        )

    def to_u16_weights(self) -> list[int]:
        """Convert normalized float weights into Substrate ``u16`` scale (0..65535)."""
        norm = self.normalized().weights
        if not norm or max(norm) <= 0.0:
            return [0 for _ in norm]
        max_val = max(norm)
        return [int(round((w / max_val) * 65535)) for w in norm]

    def to_btcli_command(
        self,
        wallet_name: str = "guardnet_validator",
        hotkey_name: str = "default",
        network: str = "test",
    ) -> str:
        """Build an executable Bittensor v11 ``btcli tx set-weights`` command string."""
        uids_arg = ",".join(str(u) for u in self.uids)
        weights_arg = ",".join(f"{w:.6f}" for w in self.normalized().weights)
        return (
            f"btcli tx set-weights --netuid {self.netuid} --mechid {self.mechid} "
            f"--uids {uids_arg} --weights {weights_arg} "
            f"--network {network} -w {wallet_name} -H {hotkey_name}"
        )


if _HAS_BITTENSOR:  # pragma: no cover - optional live Bittensor v11 runtime bridge

    class _LivePolicyAuditSynapse(_bt.Synapse):  # type: ignore[misc]
        tempo: int = 0
        mechid: int = 0
        challenge_hash: str = ""
        challenge_nonce: str = ""
        items: list[dict[str, Any]] = []
        probabilities: list[float] = []
        predicted_labels: list[int] = []
        detected_signals: list[list[str]] = []
        latency_ms: float = 0.0
        miner_uid: int | None = None
        model_version: str = ""

    class _LiveRedTeamEvalSynapse(_bt.Synapse):  # type: ignore[misc]
        tempo: int = 0
        mechid: int = 1
        target_categories: list[str] = []
        seed: int = 0
        max_proposals: int = 4
        proposals: list[dict[str, Any]] = []
        latency_ms: float = 0.0
        miner_uid: int | None = None
        model_version: str = ""
