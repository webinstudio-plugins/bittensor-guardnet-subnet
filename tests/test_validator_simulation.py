"""End-to-end async validator and 50-epoch adversarial economic tournament verification tests."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
import pytest

from guardnet.config import GuardNetConfig
from guardnet.miners import (
    CategoryLeakCheaterMiner,
    EnsembleMiner,
    HeuristicMiner,
    LatencySpoofProxyMiner,
    LazyConstantMiner,
)
from guardnet.validator import GuardNetValidator
from scripts.simulate_incentives import run_tournament


def test_async_validator_single_tempo_and_telemetry_export(tmp_path: Path) -> None:
    validator = GuardNetValidator(validator_id="val-test", config=GuardNetConfig(), seed=202612)
    miners = [EnsembleMiner(uid=0), HeuristicMiner(uid=1), LazyConstantMiner(uid=2)]

    w0, w1, tel = asyncio.run(validator.run_tempo(tempo=1, miners=miners))
    assert sum(w0.weights) == pytest.approx(1.0)
    assert sum(w1.weights) == pytest.approx(1.0)
    assert w0.weights[2] == 0.0
    assert 2 in tel.flagged_collateral_uids
    assert tel.drand_commit_hashes[0]
    assert tel.per_miner_permutation_enabled is True
    assert len(tel.challenge_nonce) == 24

    out_file = validator.export_telemetry(tmp_path / "telemetry.json")
    loaded = json.loads(out_file.read_text(encoding="utf-8"))
    assert loaded["tempos_completed"] == 1
    assert loaded["subnet"] == "GuardNet"


def test_coevolutionary_edge_case_ingestion_across_tempos() -> None:
    validator = GuardNetValidator(validator_id="val-coev", config=GuardNetConfig(), seed=101)
    miners = [EnsembleMiner(uid=0), HeuristicMiner(uid=1)]
    history = asyncio.run(validator.run_epochs(num_tempos=3, miners=miners))
    assert len(history) == 3
    assert history[0].coev_edge_cases_ingested >= 2
    assert history[1].drand_revealed_count >= 2


def test_validator_subtensor_dry_run_bridge() -> None:
    validator = GuardNetValidator(validator_id="val-bridge", config=GuardNetConfig(netuid=7))
    miners = [EnsembleMiner(uid=0), HeuristicMiner(uid=1)]
    w0, _, _ = asyncio.run(validator.run_tempo(tempo=1, miners=miners))
    receipt = validator.submit_weights_to_subtensor(w0)
    assert receipt["netuid"] == 7
    assert receipt["mechid"] == 0
    assert max(receipt["u16_weights"]) == 65535
    assert "btcli tx set-weights" in receipt["btcli_command"]


def test_validator_enforces_permutation_blinding_and_rtt_anti_spoofing() -> None:
    validator = GuardNetValidator(validator_id="val-hardened", config=GuardNetConfig(), seed=909)
    miners = [
        EnsembleMiner(uid=0),
        LatencySpoofProxyMiner(uid=9, true_wire_delay_ms=520.0, claimed_latency_ms=0.4),
        CategoryLeakCheaterMiner(uid=10),
    ]
    w0, w1, tel = asyncio.run(validator.run_tempo(tempo=1, miners=miners))
    assert w0.weights == pytest.approx([1.0, 0.0, 0.0])
    assert w1.weights == pytest.approx([1.0, 0.0, 0.0])
    assert tel.mechid_0_audits[9]["latency_spoof_detected"] is True
    assert tel.mechid_0_audits[9]["effective_latency_ms"] >= 520.0
    assert 9 in tel.flagged_collateral_uids
    assert 10 in tel.flagged_collateral_uids


def test_end_to_end_50_epoch_adversarial_tournament_proves_economic_security() -> None:
    report = asyncio.run(run_tournament(tempos=50, seed=202612))
    hm = report["headline_metrics"]

    # Honest calibrated miners capture > 99% of total subnet TAO emissions (target > 85%)
    assert hm["honest_emission_pct"] > 99.0
    assert hm["honest_specialist_emission_pct"] > 70.0
    # All 7 adversarial nodes combined driven to near-0% (< 0.5%)
    assert hm["all_adversaries_emission_pct"] < 0.5
    assert hm["lazy_emission_pct"] == 0.0
    assert hm["fp_farmer_emission_pct"] == 0.0
    assert hm["cached_lookup_emission_pct"] == 0.0
    assert hm["latency_spoof_emission_pct"] == 0.0
    assert hm["sybil_emission_pct"] < 0.25
    # Exact zero false-positive Sybil flags across 3 independent honest miners!
    assert hm["honest_false_sybil_flags"] == 0.0
    # Every adversarial strategy has strictly negative Net TAO ROI
    assert hm["all_adversaries_negative_roi"] is True

    by_name = {row["name"]: row for row in report["miner_summaries"]}
    # Both calibrated ML specialists outperform naive rule heuristic on MCC, Cost-Brier & TAO share
    for spec in ("HonestEnsemble", "HonestBayesian"):
        assert by_name[spec]["total_emission_pct"] > by_name["HonestHeuristic"]["total_emission_pct"]
        assert by_name[spec]["mean_mcc"] > by_name["HonestHeuristic"]["mean_mcc"]
        assert by_name[spec]["mean_cost_brier"] < by_name["HonestHeuristic"]["mean_cost_brier"]
        assert by_name[spec]["net_roi_tao"] > 10.0

    # All 3 Sybil cartel members pass canaries yet are caught by rolling class-conditional Pearson
    for syb in ("SybilCartelA", "SybilCartelB", "SybilCartelC"):
        assert by_name[syb]["canary_pass_rate"] == 1.0
        assert by_name[syb]["sybil_flag_rate"] >= 0.95
        assert by_name[syb]["mean_max_rolling_pearson"] >= 0.88
        assert by_name[syb]["net_roi_tao"] < 0.0

    # Validator consensus audit: honest validators > 1.0x stake efficiency, copier < 1.0x, colluder ~0.0%
    vals = {v["id"]: v for v in report["validator_summaries"]}
    assert vals["val-honest-0"]["stake_efficiency_ratio"] > 1.05
    assert vals["val-honest-1"]["stake_efficiency_ratio"] > 1.05
    assert vals["val-honest-2"]["stake_efficiency_ratio"] > 1.05
    assert vals["val-weight-copier"]["dividend_share"] < vals["val-weight-copier"]["stake_share"]
    assert vals["val-colluding-sybil"]["dividend_share"] < 0.005
