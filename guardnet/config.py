"""Bittensor v11 subnet configuration and invariant validation for GuardNet."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class GuardNetConfig:
    """Configuration for the GuardNet dual-mechanism Bittensor v11 subnet.

    Enforces key Bittensor v11 Yuma Consensus constraints:
      - ``max_allowed_uids * mechanism_count <= 256``
      - Dual mechanism emission shares sum to 1.0 (``mechid 0`` = 0.70, ``mechid 1`` = 0.30)
      - Drand timelock commit-reveal parameters and collateral slash thresholds
    """

    subnet_name: str = "GuardNet"
    netuid: int = 0
    network: str = "test"
    mechanism_count: int = 2
    max_allowed_uids: int = 128

    # Dual-mechanism emission split (Bittensor v11 multi-mechanism subnet)
    mechid_0_emission_share: float = 0.70  # Defensive policy & config classifier
    mechid_1_emission_share: float = 0.30  # Synthetic edge-case benchmark generator

    # Composite scoring parameters:
    # score = (f1_weight * F1 + brier_weight * (1 - Brier)) * exp(-latency_decay_lambda * latency_ms)
    f1_weight: float = 0.60
    brier_weight: float = 0.40
    latency_decay_lambda: float = 0.008

    # Anti-gaming & anti-collusion hyperparameters
    canary_count_per_batch: int = 4
    batch_size: int = 36
    canary_max_error: float = 0.20  # Canary prob must be within 0.20 of ground truth {0.0, 1.0}
    sybil_residual_cosine_threshold: float = 0.92
    sybil_penalty_exponent: float = 12.0
    sybil_hard_zero_threshold: float = 0.96
    min_collateral_alpha: float = 5.0
    collateral_slash_strikes: int = 1

    # Weight smoothing & Yuma consensus
    ema_alpha: float = 0.35
    yuma_kappa: float = 0.50
    yuma_bond_alpha: float = 0.20
    commit_reveal_enabled: bool = True
    commit_reveal_period_tempos: int = 1
    tempo_blocks: int = 360

    # Payment & operator metadata (Webin Studio isolated entity)
    base_usdc_receiver: str = "0xBCb931F98F736BDa1896644D34Be817CDDE63887"
    service_manifest_url: str = (
        "https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/services.json"
    )
    mcp_endpoint_url: str = (
        "https://webinstudio-x402-mcp-gateway.thenthenthen.workers.dev/mcp"
    )
    openapi_endpoint_url: str = (
        "https://webinstudio-x402-mcp-gateway.thenthenthen.workers.dev/openapi.json"
    )
    extra_tags: tuple[str, ...] = field(default_factory=lambda: ("defensive", "mcp", "v11"))

    def __post_init__(self) -> None:
        if self.mechanism_count < 1:
            raise ValueError("mechanism_count must be >= 1")
        if self.max_allowed_uids < 1:
            raise ValueError("max_allowed_uids must be >= 1")
        if self.max_allowed_uids * self.mechanism_count > 256:
            raise ValueError(
                "Bittensor v11 Yuma invariant violated: "
                f"max_allowed_uids ({self.max_allowed_uids}) * "
                f"mechanism_count ({self.mechanism_count}) must be <= 256"
            )
        share_sum = self.mechid_0_emission_share + self.mechid_1_emission_share
        if abs(share_sum - 1.0) > 1e-6:
            raise ValueError(f"Mechanism emission shares must sum to 1.0, got {share_sum}")
        if abs((self.f1_weight + self.brier_weight) - 1.0) > 1e-6:
            raise ValueError("f1_weight + brier_weight must equal 1.0")
        if not (0.0 < self.ema_alpha <= 1.0):
            raise ValueError("ema_alpha must be in (0, 1]")
        if not (0.0 < self.yuma_kappa < 1.0):
            raise ValueError("yuma_kappa must be in (0, 1)")

    @property
    def mechanism_splits(self) -> dict[int, float]:
        return {
            0: self.mechid_0_emission_share,
            1: self.mechid_1_emission_share,
        }
