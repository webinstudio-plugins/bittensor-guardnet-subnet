"""Bittensor v11 Yuma Consensus & Multi-Mechanism Emission Simulator.

Implements stake-weighted consensus clipping (``kappa`` threshold), Bittensor Yuma
trust & consensus-sigmoid gating (suppressing colluding minority validators),
EMA bond accumulation with Yuma2 out-of-consensus penalty, validator dividends,
and multi-mechanism emission splitting (``mechid 0`` 70% + ``mechid 1`` 30%)
while enforcing the Bittensor v11 invariant:
``max_allowed_uids * mechanism_count <= 256``.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import numpy as np


@dataclass
class MechanismConsensusResult:
    """Single-mechanism Yuma Consensus outputs for one tempo."""

    mechid: int
    consensus_weights: np.ndarray  # shape (N,)
    clipped_weights: np.ndarray    # shape (V, N)
    miner_incentives: np.ndarray   # shape (N,), sums to 1 (or 0 if all zero)
    validator_trust: np.ndarray    # shape (V,)
    validator_dividends: np.ndarray  # shape (V,), sums to 1 (or 0 if all zero)
    bonds: np.ndarray              # shape (V, N)
    miner_trust: np.ndarray = field(default_factory=lambda: np.array([], dtype=np.float64))
    consensus_sigmoid: np.ndarray = field(default_factory=lambda: np.array([], dtype=np.float64))


@dataclass
class MultiMechanismEpochResult:
    """Combined Bittensor v11 multi-mechanism epoch distribution."""

    tempo: int
    per_mechanism: dict[int, MechanismConsensusResult]
    mechanism_splits: dict[int, float]
    combined_miner_emissions: np.ndarray     # shape (N,), sums to 1.0
    combined_validator_dividends: np.ndarray  # shape (V,), sums to 1.0
    metadata: dict[str, float] = field(default_factory=dict)


def _normalize_rows(matrix: np.ndarray) -> np.ndarray:
    arr = np.maximum(np.asarray(matrix, dtype=np.float64), 0.0)
    row_sums = arr.sum(axis=1, keepdims=True)
    out = np.zeros_like(arr)
    nz = row_sums[:, 0] > 0.0
    out[nz] = arr[nz] / row_sums[nz]
    return out


def _normalize_vec(vec: np.ndarray) -> np.ndarray:
    arr = np.maximum(np.asarray(vec, dtype=np.float64), 0.0)
    total = float(arr.sum())
    if total <= 0.0:
        return np.zeros_like(arr)
    return arr / total


def stake_weighted_consensus(
    weights: np.ndarray,
    stakes: np.ndarray,
    kappa: float = 0.50,
) -> np.ndarray:
    """Compute Bittensor Yuma stake-weighted consensus threshold ``C_j`` per miner UID.

    For each miner ``j``, ``C_j`` is the largest weight value ``w`` such that the
    total stake of validators assigning weight ``>= w`` to miner ``j`` is at least ``kappa``.
    """
    w_norm = _normalize_rows(weights)
    s_norm = _normalize_vec(stakes)
    _, n_miners = w_norm.shape
    consensus = np.zeros(n_miners, dtype=np.float64)

    for j in range(n_miners):
        col = w_norm[:, j]
        order = np.argsort(-col, kind="mergesort")
        cum_stake = 0.0
        chosen = 0.0
        for idx in order:
            cum_stake += float(s_norm[idx])
            if cum_stake >= kappa - 1e-12:
                chosen = float(col[idx])
                break
        consensus[j] = chosen
    return consensus


class MultiMechanismYumaSimulator:
    """Stateful multi-mechanism Yuma2 Consensus simulator for Bittensor v11 subnets."""

    def __init__(
        self,
        num_validators: int,
        num_miners: int,
        mechanism_splits: dict[int, float] | None = None,
        kappa: float = 0.50,
        bond_alpha: float = 0.20,
        max_allowed_uids: int = 128,
        consensus_rho: float = 10.0,
        bonds_penalty: float = 0.80,
    ) -> None:
        splits = mechanism_splits or {0: 0.70, 1: 0.30}
        mech_count = len(splits)
        if max_allowed_uids * mech_count > 256:
            raise ValueError(
                f"Bittensor v11 constraint violated: max_allowed_uids ({max_allowed_uids}) "
                f"* mechanism_count ({mech_count}) > 256"
            )
        if num_miners > max_allowed_uids:
            raise ValueError(
                f"num_miners ({num_miners}) exceeds max_allowed_uids ({max_allowed_uids})"
            )
        if abs(sum(splits.values()) - 1.0) > 1e-6:
            raise ValueError("mechanism_splits must sum to 1.0")

        self.num_validators = num_validators
        self.num_miners = num_miners
        self.mechanism_splits = dict(splits)
        self.kappa = kappa
        self.bond_alpha = bond_alpha
        self.max_allowed_uids = max_allowed_uids
        self.consensus_rho = consensus_rho
        self.bonds_penalty = float(np.clip(bonds_penalty, 0.0, 1.0))

        # Independent bond matrix per mechanism (v11 multi-mechanism property)
        self._bonds: dict[int, np.ndarray] = {
            mechid: np.zeros((num_validators, num_miners), dtype=np.float64)
            for mechid in self.mechanism_splits
        }

    def step_mechanism(
        self,
        mechid: int,
        weights: np.ndarray,
        stakes: np.ndarray,
    ) -> MechanismConsensusResult:
        """Run one Yuma2 Consensus epoch for a single ``mechid``."""
        w_norm = _normalize_rows(weights)
        s_norm = _normalize_vec(stakes)
        if w_norm.shape != (self.num_validators, self.num_miners):
            raise ValueError(
                f"Expected weight matrix shape {(self.num_validators, self.num_miners)}, "
                f"got {w_norm.shape}"
            )
        if s_norm.shape != (self.num_validators,):
            raise ValueError(
                f"Expected stake vector shape {(self.num_validators,)}, got {s_norm.shape}"
            )

        consensus = stake_weighted_consensus(w_norm, s_norm, kappa=self.kappa)
        clipped = np.minimum(w_norm, consensus[np.newaxis, :])

        # Miner trust T_j = fraction of stake assigning positive weight to miner j
        miner_trust = s_norm @ (w_norm > 1e-9).astype(np.float64)
        # Smooth Bittensor Yuma consensus sigmoid gate suppressing minority-backed miners
        consensus_sig = 1.0 / (1.0 + np.exp(-self.consensus_rho * (miner_trust - self.kappa)))

        # Miner incentive I_j proportional to stake-weighted clipped weight * consensus sigmoid
        raw_rank = s_norm @ clipped
        raw_incentive = raw_rank * consensus_sig
        incentives = _normalize_vec(raw_incentive)

        # Validator trust = fraction of validator's weight surviving consensus clipping
        validator_trust = clipped.sum(axis=1)

        # Yuma2 bond weights: heavily penalize out-of-consensus excess weights (collusion / weight copying)
        # W_bond_ij = clipped_ij * (1 - bonds_penalty * (1 - validator_trust_i))
        trust_factor = 1.0 - self.bonds_penalty * (1.0 - validator_trust)
        bond_weights = clipped * trust_factor[:, np.newaxis]

        weighted_bonds = s_norm[:, np.newaxis] * bond_weights
        col_sums = weighted_bonds.sum(axis=0, keepdims=True)
        delta_bonds = np.zeros_like(weighted_bonds)
        nz = col_sums[0, :] > 0.0
        delta_bonds[:, nz] = weighted_bonds[:, nz] / col_sums[:, nz]

        prev_bonds = self._bonds[mechid]
        if float(prev_bonds.sum()) == 0.0:
            new_bonds = delta_bonds
        else:
            new_bonds = (1.0 - self.bond_alpha) * prev_bonds + self.bond_alpha * delta_bonds
        self._bonds[mechid] = new_bonds

        # Validator dividends D_i = normalize(sum_j B_ij * I_j)
        raw_dividends = new_bonds @ incentives
        dividends = _normalize_vec(raw_dividends)

        return MechanismConsensusResult(
            mechid=mechid,
            consensus_weights=consensus,
            clipped_weights=clipped,
            miner_incentives=incentives,
            validator_trust=validator_trust,
            validator_dividends=dividends,
            bonds=new_bonds.copy(),
            miner_trust=miner_trust,
            consensus_sigmoid=consensus_sig,
        )

    def step_epoch(
        self,
        tempo: int,
        mechanism_weight_matrices: dict[int, np.ndarray],
        stakes: np.ndarray,
    ) -> MultiMechanismEpochResult:
        """Execute one full Bittensor v11 multi-mechanism epoch across all mechanisms."""
        per_mech: dict[int, MechanismConsensusResult] = {}
        combined_miners = np.zeros(self.num_miners, dtype=np.float64)
        combined_validators = np.zeros(self.num_validators, dtype=np.float64)

        active_split_sum = 0.0
        for mechid, split in self.mechanism_splits.items():
            if mechid not in mechanism_weight_matrices:
                raise KeyError(f"Missing weight matrix for mechid={mechid}")
            res = self.step_mechanism(mechid, mechanism_weight_matrices[mechid], stakes)
            per_mech[mechid] = res
            if float(res.miner_incentives.sum()) > 0.0:
                combined_miners += split * res.miner_incentives
                combined_validators += split * res.validator_dividends
                active_split_sum += split

        if active_split_sum > 0.0:
            combined_miners = _normalize_vec(combined_miners)
            combined_validators = _normalize_vec(combined_validators)

        return MultiMechanismEpochResult(
            tempo=tempo,
            per_mechanism=per_mech,
            mechanism_splits=dict(self.mechanism_splits),
            combined_miner_emissions=combined_miners,
            combined_validator_dividends=combined_validators,
            metadata={"active_split_sum": active_split_sum},
        )
