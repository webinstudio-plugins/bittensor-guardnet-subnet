"""GuardNet — Decentralized Defensive AI-Agent & MCP Policy Classification Subnet (Bittensor v11)."""

from guardnet.config import GuardNetConfig
from guardnet.protocol import (
    MechanismWeights,
    PolicyAuditSynapse,
    RedTeamEvalSynapse,
    bittensor_available,
)

__all__ = [
    "GuardNetConfig",
    "MechanismWeights",
    "PolicyAuditSynapse",
    "RedTeamEvalSynapse",
    "bittensor_available",
]
__version__ = "0.1.0"
