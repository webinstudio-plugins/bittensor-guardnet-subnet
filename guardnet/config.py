"""Bittensor v11 subnet configuration and invariant validation for GuardNet."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class GuardNetConfig:
    """Configuration for the GuardNet dual-mechanism Bittensor v11 subnet.

    Enforces key Bittensor v11 Yuma Consensus constraints:
      - ``max_allowed_uids * mechanism_count <= 256``
      - Dual mechanism emission shares sum to 1.0 (``mechid 0`` = 0.70, ``mechid 1`` = 0.30)
      - Hardened anti-gaming weights (F1 + MCC + asymmetric cost-weighted Brier + SLA-banded latency)
      - Multi-tempo rolling residual correlation & Drand timelock commit-reveal parameters
    """

    subnet_name: str = "GuardNet"
    netuid: int = 0
    network: str = "test"
    mechanism_count: int = 2
    max_allowed_uids: int = 128

    # Dual-mechanism emission split (Bittensor v11 multi-mechanism subnet)
    mechid_0_emission_share: float = 0.70  # Defensive policy & config classifier
    mechid_1_emission_share: float = 0.30  # Synthetic edge-case benchmark generator

    # Legacy helper weights (preserved for direct compute_composite_score compatibility)
    f1_weight: float = 0.60
    brier_weight: float = 0.40
    latency_decay_lambda: float = 0.008

    # Hardened mechid 0 composite weights:
    # Q = score_f1_weight * F1 + score_mcc_weight * max(0, MCC) + score_brier_weight * (1 - cost_brier)
    score_f1_weight: float = 0.35
    score_mcc_weight: float = 0.30
    score_brier_weight: float = 0.35
    fp_brier_cost_weight: float = 1.50  # Enterprise alert-fatigue penalty on benign false positives
    max_acceptable_fpr: float = 0.25
    hard_fpr_slash_threshold: float = 0.85
    min_mcc_skill_threshold: float = 0.05

    # Validator-measured RTT latency SLA & anti-spoofing bounds
    latency_sla_grace_ms: float = 25.0  # Real-time local models <= 25ms incur zero latency decay
    latency_hard_timeout_ms: float = 1000.0
    latency_spoof_ratio_threshold: float = 5.0
    latency_spoof_min_observed_ms: float = 120.0

    # Anti-gaming, anti-memorization & multi-tempo anti-collusion hyperparameters
    canary_count_per_batch: int = 4
    batch_size: int = 36
    canary_max_error: float = 0.20  # Canary prob must be within 0.20 of ground truth {0.0, 1.0}
    blind_wire_categories: bool = True  # NEVER leak ground-truth categories over Synapse wire
    per_miner_permutation: bool = True  # Per-miner secret batch ordering defeats copy-by-index
    challenge_freshness_window_s: float = 15.0

    sybil_residual_cosine_threshold: float = 0.92
    sybil_penalty_exponent: float = 12.0
    sybil_hard_zero_threshold: float = 0.96
    sybil_window_tempos: int = 5
    sybil_rolling_pearson_threshold: float = 0.84
    sybil_rolling_hard_zero_threshold: float = 0.90
    min_collateral_alpha: float = 5.0
    collateral_slash_strikes: int = 1

    # Weight smoothing, Yuma2 consensus & TAO economic accounting
    ema_alpha: float = 0.35
    yuma_kappa: float = 0.50
    yuma_bond_alpha: float = 0.20
    yuma_consensus_rho: float = 10.0
    yuma_bonds_penalty: float = 0.80
    commit_reveal_enabled: bool = True
    commit_reveal_period_tempos: int = 1
    tempo_blocks: int = 360
    tao_emission_per_tempo: float = 1.0
    registration_burn_tao: float = 0.50
    collateral_slash_penalty_tao: float = 0.50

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
        hardened_sum = self.score_f1_weight + self.score_mcc_weight + self.score_brier_weight
        if abs(hardened_sum - 1.0) > 1e-6:
            raise ValueError("score_f1_weight + score_mcc_weight + score_brier_weight must equal 1.0")
        if not (0.0 < self.ema_alpha <= 1.0):
            raise ValueError("ema_alpha must be in (0, 1]")
        if not (0.0 < self.yuma_kappa < 1.0):
            raise ValueError("yuma_kappa must be in (0, 1)")
        if self.latency_sla_grace_ms < 0.0:
            raise ValueError("latency_sla_grace_ms must be >= 0")
        if self.latency_hard_timeout_ms <= self.latency_sla_grace_ms:
            raise ValueError("latency_hard_timeout_ms must exceed latency_sla_grace_ms")

    @property
    def mechanism_splits(self) -> dict[int, float]:
        return {
            0: self.mechid_0_emission_share,
            1: self.mechid_1_emission_share,
        }
