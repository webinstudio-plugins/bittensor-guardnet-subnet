"""Tests for Bittensor v11 ``services.json`` manifest schema and Alpha-burn economics."""

from __future__ import annotations

import json
from pathlib import Path
import pytest

from guardnet.config import GuardNetConfig
from guardnet.services_manifest import (
    build_btcli_set_service_command,
    build_services_manifest,
    project_service_economics,
    validate_services_manifest,
)

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_services_json_file_passes_v11_schema_validation() -> None:
    manifest_path = REPO_ROOT / "services.json"
    assert manifest_path.exists()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    errors = validate_services_manifest(manifest)
    assert errors == []


def test_manifest_contains_mcp_openapi_gamma_and_x402_receiver() -> None:
    manifest = build_services_manifest(GuardNetConfig())
    svc_types = {s["type"] for s in manifest["services"]}
    assert svc_types == {"mcp", "openapi"}

    payments = {p["type"]: p for p in manifest["payments"]}
    assert payments["gamma"]["signature"] == "btauth/1"
    assert payments["x402"]["asset"] == "USDC"
    assert payments["x402"]["network"] == "base"
    assert payments["x402"]["receiver"] == "0xBCb931F98F736BDa1896644D34Be817CDDE63887"


def test_validator_rejects_invalid_manifest_mutations() -> None:
    bad = build_services_manifest()
    bad["version"] = 2
    bad["services"] = [{"type": "mcp", "endpoint": "http://insecure.example.invalid"}]
    bad["payments"] = [{"type": "gamma", "signature": "wrong"}, {"type": "x402", "receiver": "bad"}]
    errs = validate_services_manifest(bad)
    assert len(errs) >= 4


def test_btcli_set_service_command_format() -> None:
    cmd = build_btcli_set_service_command(
        netuid=42,
        manifest_url="https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/services.json",
        network="test",
    )
    assert "btcli tx set-service" in cmd
    assert "--netuid 42" in cmd
    assert "services.json" in cmd
    assert "--network test" in cmd


def test_gamma_and_x402_alpha_burn_economics_projection() -> None:
    proj = project_service_economics(
        monthly_scans=1_000_000,
        price_per_scan_usd=0.002,
        gamma_share=0.60,
        x402_buyback_burn_ratio=0.25,
    )
    assert proj.gross_monthly_usd == pytest.approx(2000.0)
    assert proj.gamma_monthly_usd == pytest.approx(1200.0)
    assert proj.x402_monthly_usd == pytest.approx(800.0)
    assert proj.estimated_alpha_burn_usd == pytest.approx(1400.0)
