"""Bittensor v11 Native ``set_service`` Manifest Builder, Validator & Economics Module.

Exposes GuardNet's validator-aggregated defensive policy firewall as a pay-per-call
MCP + OpenAPI service accepting BOTH:
  - Bittensor v11 ``Gamma`` service credits (``btauth/1`` hotkey signatures)
  - ``x402`` Base USDC micropayments (Webin Studio isolated receiver)
"""

from __future__ import annotations

from dataclasses import dataclass
import json
from pathlib import Path
from typing import Any

from guardnet.config import GuardNetConfig


@dataclass(frozen=True)
class RevenueProjection:
    """Monthly external service revenue & Subnet Alpha-burn projection."""

    monthly_scans: int
    price_per_scan_usd: float
    gamma_share: float
    x402_share: float
    gross_monthly_usd: float
    gamma_monthly_usd: float
    x402_monthly_usd: float
    estimated_alpha_burn_usd: float


def build_services_manifest(config: GuardNetConfig | None = None) -> dict[str, Any]:
    """Construct a Bittensor v11 compliant ``services.json`` manifest for ``btcli tx set-service``."""
    cfg = config or GuardNetConfig()
    return {
        "version": 1,
        "subnet": {
            "name": cfg.subnet_name,
            "netuid": cfg.netuid,
            "network": cfg.network,
            "mechanism_count": cfg.mechanism_count,
            "mechanism_emission_split": {
                "mechid_0_defensive_classifier": cfg.mechid_0_emission_share,
                "mechid_1_edge_case_synthesizer": cfg.mechid_1_emission_share,
            },
            "operator": "Webin Studio",
        },
        "services": [
            {
                "type": "mcp",
                "name": "guardnet-mcp-policy-firewall",
                "endpoint": cfg.mcp_endpoint_url,
                "description": (
                    "Validator-aggregated defensive MCP tool-config & prompt-boundary "
                    "firewall powered by GuardNet Bittensor v11 miners."
                ),
                "pricing": {
                    "unit": "per_scan",
                    "usd": 0.002,
                    "free_tier_testnet": True,
                },
            },
            {
                "type": "openapi",
                "name": "guardnet-rest-audit-api",
                "endpoint": cfg.openapi_endpoint_url,
                "description": (
                    "OpenAPI 3.1 REST endpoint for CI/CD MCP manifest compliance audits "
                    "and Unicode/permission-drift scoring."
                ),
                "pricing": {
                    "unit": "per_scan",
                    "usd": 0.002,
                    "free_tier_testnet": True,
                },
            },
        ],
        "payments": [
            {
                "type": "gamma",
                "signature": "btauth/1",
                "alpha_burn_mechanism": "Minting Gamma service credits burns GuardNet Subnet Alpha",
            },
            {
                "type": "x402",
                "network": "base",
                "asset": "USDC",
                "receiver": cfg.base_usdc_receiver,
                "unit_price_usdc": "0.002",
            },
        ],
        "prior_work_disclosure": {
            "note": (
                "Webin Studio previously shipped standalone IDE security extensions "
                "(webin-mcp-guard, AgentShield) and an x402 MCP gateway. 100% of GuardNet's "
                "Bittensor v11 subnet protocol, dual-mechanism incentive engine, metamorphic "
                "challenge generator, Yuma simulator, and testnet deployment code is freshly "
                "authored for the 2026 Bittensor Global Hackathon."
            )
        },
    }


def validate_services_manifest(manifest: dict[str, Any]) -> list[str]:
    """Validate Bittensor v11 ``services.json`` schema invariants. Returns list of error strings."""
    errors: list[str] = []
    if manifest.get("version") != 1:
        errors.append("version must be integer 1")

    services = manifest.get("services")
    if not isinstance(services, list) or not services:
        errors.append("services must be a non-empty list")
    else:
        svc_types = {s.get("type") for s in services if isinstance(s, dict)}
        if "mcp" not in svc_types:
            errors.append("services must include an 'mcp' endpoint")
        if "openapi" not in svc_types:
            errors.append("services must include an 'openapi' endpoint")
        for idx, svc in enumerate(services):
            ep = str(svc.get("endpoint", ""))
            if not ep.startswith("https://"):
                errors.append(f"services[{idx}].endpoint must be an https:// URL")

    payments = manifest.get("payments")
    if not isinstance(payments, list) or not payments:
        errors.append("payments must be a non-empty list")
    else:
        by_type = {p.get("type"): p for p in payments if isinstance(p, dict)}
        if "gamma" not in by_type:
            errors.append("payments must include 'gamma'")
        elif by_type["gamma"].get("signature") != "btauth/1":
            errors.append("gamma payment must declare signature 'btauth/1'")
        if "x402" not in by_type:
            errors.append("payments must include 'x402'")
        else:
            recv = str(by_type["x402"].get("receiver", ""))
            if not (recv.startswith("0x") and len(recv) == 42):
                errors.append("x402 receiver must be a valid 42-char EVM address")

    return errors


def build_btcli_set_service_command(
    netuid: int,
    manifest_url: str,
    network: str = "test",
    wallet_name: str = "guardnet_owner",
    hotkey_name: str = "default",
) -> str:
    """Return the exact Bittensor v11 ``btcli tx set-service`` CLI invocation."""
    return (
        f"btcli tx set-service --netuid {netuid} --url {manifest_url} "
        f"--network {network} -w {wallet_name} -H {hotkey_name}"
    )


def project_service_economics(
    monthly_scans: int,
    price_per_scan_usd: float = 0.002,
    gamma_share: float = 0.60,
    x402_buyback_burn_ratio: float = 0.25,
) -> RevenueProjection:
    """Compute non-emission external revenue and Subnet Alpha-burn value accrual."""
    if monthly_scans < 0:
        raise ValueError("monthly_scans must be >= 0")
    if not (0.0 <= gamma_share <= 1.0):
        raise ValueError("gamma_share must be in [0, 1]")
    x402_share = 1.0 - gamma_share
    gross = monthly_scans * price_per_scan_usd
    gamma_usd = gross * gamma_share
    x402_usd = gross * x402_share
    # Gamma credits directly burn Subnet Alpha; optional treasury buyback burns a fraction of x402
    alpha_burn = gamma_usd + x402_usd * x402_buyback_burn_ratio
    return RevenueProjection(
        monthly_scans=monthly_scans,
        price_per_scan_usd=price_per_scan_usd,
        gamma_share=gamma_share,
        x402_share=x402_share,
        gross_monthly_usd=round(gross, 4),
        gamma_monthly_usd=round(gamma_usd, 4),
        x402_monthly_usd=round(x402_usd, 4),
        estimated_alpha_burn_usd=round(alpha_burn, 4),
    )


def write_services_manifest(path: str | Path, config: GuardNetConfig | None = None) -> dict[str, Any]:
    """Serialize validated ``services.json`` to disk."""
    manifest = build_services_manifest(config)
    errs = validate_services_manifest(manifest)
    if errs:
        raise ValueError(f"Invalid services manifest: {errs}")
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest
