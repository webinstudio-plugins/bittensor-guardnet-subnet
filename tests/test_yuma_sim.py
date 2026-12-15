"""Tests for Bittensor v11 Multi-Mechanism Yuma Consensus Simulator."""

from __future__ import annotations

import numpy as np
import pytest

from guardnet.yuma_sim import MultiMechanismYumaSimulator, stake_weighted_consensus


def test_stake_weighted_consensus_kappa_median() -> None:
    weights = np.array(
        [
            [0.80, 0.20],
            [0.60, 0.40],
            [0.10, 0.90],
        ],
        dtype=np.float64,
    )
    stakes = np.array([0.40, 0.40, 0.20], dtype=np.float64)
    consensus = stake_weighted_consensus(weights, stakes, kappa=0.50)
    # Miner 0: 0.80 has 0.40 stake (<0.50), adding 0.60 reaches 0.80 stake -> C_0 = 0.60
    # Miner 1: 0.90 has 0.20 stake (<0.50), adding 0.40 reaches 0.60 stake -> C_1 = 0.40
    assert consensus[0] == pytest.approx(0.60)
    assert consensus[1] == pytest.approx(0.40)


def test_yuma_clips_outlier_validator_and_reduces_trust() -> None:
    yuma = MultiMechanismYumaSimulator(num_validators=3, num_miners=2, mechanism_splits={0: 0.7, 1: 0.3})
    stakes = np.array([0.50, 0.35, 0.15])
    W = np.array(
        [
            [0.90, 0.10],
            [0.90, 0.10],
            [0.00, 1.00],  # rogue outlier validator
        ]
    )
    res = yuma.step_mechanism(0, W, stakes)
    assert res.validator_trust[0] == pytest.approx(1.0)
    assert res.validator_trust[1] == pytest.approx(1.0)
    assert res.validator_trust[2] < 0.20
    assert res.validator_dividends[2] < stakes[2]


def test_dual_mechanism_70_30_emission_conservation() -> None:
    yuma = MultiMechanismYumaSimulator(num_validators=2, num_miners=2, mechanism_splits={0: 0.70, 1: 0.30})
    stakes = np.array([0.60, 0.40])
    # Miner 0 wins 100% of mechid 0; Miner 1 wins 100% of mechid 1
    W0 = np.array([[1.0, 0.0], [1.0, 0.0]])
    W1 = np.array([[0.0, 1.0], [0.0, 1.0]])
    epoch = yuma.step_epoch(tempo=1, mechanism_weight_matrices={0: W0, 1: W1}, stakes=stakes)
    assert epoch.combined_miner_emissions[0] == pytest.approx(0.70)
    assert epoch.combined_miner_emissions[1] == pytest.approx(0.30)
    assert float(epoch.combined_miner_emissions.sum()) == pytest.approx(1.0)
    assert float(epoch.combined_validator_dividends.sum()) == pytest.approx(1.0)


def test_independent_bond_matrices_per_mechanism() -> None:
    yuma = MultiMechanismYumaSimulator(num_validators=2, num_miners=2, mechanism_splits={0: 0.70, 1: 0.30})
    stakes = np.array([0.5, 0.5])
    W0 = np.array([[1.0, 0.0], [1.0, 0.0]])
    W1 = np.array([[0.0, 1.0], [0.0, 1.0]])
    epoch = yuma.step_epoch(tempo=1, mechanism_weight_matrices={0: W0, 1: W1}, stakes=stakes)
    assert not np.allclose(epoch.per_mechanism[0].bonds, epoch.per_mechanism[1].bonds)


def test_yuma_enforces_v11_max_uids_times_mechanisms_le_256() -> None:
    with pytest.raises(ValueError, match="> 256"):
        MultiMechanismYumaSimulator(
            num_validators=2,
            num_miners=2,
            mechanism_splits={0: 0.5, 1: 0.5},
            max_allowed_uids=200,
        )


def test_yuma_neutralizes_colluding_minority_validator_pumping_sybils() -> None:
    yuma = MultiMechanismYumaSimulator(num_validators=4, num_miners=4, mechanism_splits={0: 0.7, 1: 0.3})
    stakes = np.array([0.40, 0.30, 0.15, 0.15])
    # First 3 validators (85% stake) reward honest miners 0,1; 4th validator (15% stake) pumps Sybils 2,3
    W = np.array(
        [
            [0.60, 0.40, 0.00, 0.00],
            [0.55, 0.45, 0.00, 0.00],
            [0.58, 0.42, 0.00, 0.00],
            [0.00, 0.00, 0.50, 0.50],
        ]
    )
    res = yuma.step_mechanism(0, W, stakes)
    assert res.miner_incentives[2] == pytest.approx(0.0)
    assert res.miner_incentives[3] == pytest.approx(0.0)
    assert res.miner_incentives[0] + res.miner_incentives[1] == pytest.approx(1.0)
    assert res.validator_trust[3] == pytest.approx(0.0)
    assert res.validator_dividends[3] == pytest.approx(0.0)


def test_yuma2_bonds_penalty_clips_stale_weight_copier_below_stake() -> None:
    yuma = MultiMechanismYumaSimulator(
        num_validators=3, num_miners=3, mechanism_splits={0: 0.7, 1: 0.3}, bonds_penalty=0.80
    )
    stakes = np.array([0.50, 0.35, 0.15])
    W = np.array(
        [
            [0.65, 0.35, 0.00],
            [0.62, 0.38, 0.00],
            [0.35, 0.35, 0.30],  # stale drifted weight copier leaking onto slashed UID 2
        ]
    )
    res = yuma.step_mechanism(0, W, stakes)
    assert res.validator_dividends[2] < stakes[2]
    assert res.validator_dividends[0] > stakes[0]
