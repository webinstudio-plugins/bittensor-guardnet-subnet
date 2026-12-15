"""Zero-cost standalone GuardNet validator + local miners CLI demonstration."""

from __future__ import annotations

import argparse
import asyncio
from pathlib import Path
import sys

_REPO_ROOT = str(Path(__file__).resolve().parents[1])
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

from guardnet.config import GuardNetConfig
from guardnet.validator import GuardNetValidator
from scripts.simulate_incentives import build_default_miners


async def _run(tempos: int, out_path: str) -> None:
    cfg = GuardNetConfig()
    validator = GuardNetValidator(validator_id="local-demo-validator", config=cfg)
    miners = build_default_miners()

    print(f"Starting GuardNet zero-cost validator demo ({tempos} tempos, {len(miners)} miners)...")
    for t in range(1, tempos + 1):
        w0, w1, tel = await validator.run_tempo(tempo=t, miners=miners)
        print(
            f"[Tempo {t:02d}] mechid0_top={w0.weights[0]:.3f} "
            f"mechid1_top={w1.weights[0]:.3f} "
            f"coev_ingested={tel.coev_edge_cases_ingested} "
            f"flagged_collateral_uids={tel.flagged_collateral_uids}"
        )

    exported = validator.export_telemetry(Path(out_path))
    print(f"Exported validator telemetry -> {exported}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run local GuardNet validator demo")
    parser.add_argument("--tempos", type=int, default=5)
    parser.add_argument("--telemetry", type=str, default="reports/validator_telemetry.json")
    args = parser.parse_args()
    asyncio.run(_run(args.tempos, args.telemetry))


if __name__ == "__main__":
    main()
