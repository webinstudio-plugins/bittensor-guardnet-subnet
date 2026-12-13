"""End-to-end async validator and 20-tempo economic tournament verification tests."""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
import pytest

from guardnet.config import GuardNetConfig
from guardnet.miners import EnsembleMiner, HeuristicMiner, LazyConstantMiner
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


def test_end_to_end_20_tempo_tournament_proves_honest_dominance_and_sybil_crushing() -> None:
    report = asyncio.run(run_tournament(tempos=20, seed=202612))
    hm = report["headline_metrics"]

    # Honest calibrated miners capture > 90% of total subnet emissions
    assert hm["honest_emission_pct"] > 90.0
    # Lazy constant miner and Sybil clone pair are crushed to 0.00%
    assert hm["lazy_emission_pct"] == 0.0
    assert hm["sybil_emission_pct"] == 0.0
    # High-latency 520ms proxy heavily suppressed by exponential latency decay
    assert hm["high_latency_emission_pct"] < 5.0
    # Zero false-positive Sybil flags on honest independent miners
    assert hm["honest_false_sybil_flags"] == 0.0

    # Calibrated HonestEnsemble must beat fast HonestHeuristic on total emissions & Brier
    by_name = {row["name"]: row for row in report["miner_summaries"]}
    assert by_name["HonestEnsemble"]["total_emission_pct"] > by_name["HonestHeuristic"]["total_emission_pct"]
    assert by_name["HonestEnsemble"]["mean_brier"] < by_name["HonestHeuristic"]["mean_brier"]
    assert by_name["SybilCloneA"]["sybil_flag_rate"] == 1.0
    assert by_name["SybilCloneB"]["sybil_flag_rate"] == 1.0

    # Drand-delayed weight-copying validator must earn strictly less dividend share than its 15% stake
    vd = hm["validator_dividend_shares"]
    assert vd["val_weight_copier_stake_15pct"] < 0.15
    assert vd["val_honest_0_stake_50pct"] > 0.50
