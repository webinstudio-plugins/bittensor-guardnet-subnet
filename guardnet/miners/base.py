"""Abstract miner interface for GuardNet dual-mechanism participation."""

from __future__ import annotations

from abc import ABC, abstractmethod

from guardnet.protocol import PolicyAuditSynapse, RedTeamEvalSynapse


class BaseGuardMiner(ABC):
    """Base interface shared by honest reference miners and adversarial test miners."""

    def __init__(self, uid: int, name: str, archetype: str, model_version: str) -> None:
        self.uid = uid
        self.name = name
        self.archetype = archetype
        self.model_version = model_version

    @abstractmethod
    def audit_policy(self, synapse: PolicyAuditSynapse) -> PolicyAuditSynapse:
        """Respond to a ``mechid 0`` defensive classification batch."""

    @abstractmethod
    def propose_edge_cases(self, synapse: RedTeamEvalSynapse) -> RedTeamEvalSynapse:
        """Respond to a ``mechid 1`` synthetic defensive edge-case request."""
