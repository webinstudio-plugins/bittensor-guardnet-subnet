"""Generate Hi-DPI 1920x1080 showcase screenshots and 1080p walkthrough video for GuardNet.

Uses an isolated headless Playwright Chromium binary (never connects to user Chrome)
and ffmpeg to produce HackQuest Track 1 submission media under ``demo/``:
  - demo/01_guardnet_overview_1920x1080.png
  - demo/02_sybil_yuma_curves_1920x1080.png
  - demo/03_gamma_x402_sandbox_1920x1080.png
  - demo/guardnet_demo_1080p.mp4 (1920x1080, 30fps, H.264 yuv420p, ~68s, < 8 MB)
"""

from __future__ import annotations

import argparse
from contextlib import contextmanager
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import math
import os
from pathlib import Path
import subprocess
import threading
from typing import Iterator

from playwright.sync_api import Page, sync_playwright

REPO_ROOT = Path(__file__).resolve().parent.parent
DEMO_DIR = REPO_ROOT / "demo"
LIVE_DASHBOARD_URL = (
    "https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/dashboard/"
)

FPS = 30
TOTAL_SECONDS = 68.0
TOTAL_FRAMES = int(FPS * TOTAL_SECONDS)  # 2040 frames


class _QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:  # noqa: A002
        return


@contextmanager
def serve_repo_locally() -> Iterator[str]:
    """Serve the repository root on an ephemeral localhost port for crisp deterministic capture."""
    handler = partial(_QuietHandler, directory=str(REPO_ROOT))
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{port}/dashboard/index.html"
    finally:
        server.shutdown()
        server.server_close()


def find_chromium_executable() -> str | None:
    """Locate an installed headless Playwright Chromium binary."""
    local_app = os.environ.get("LOCALAPPDATA", "")
    candidates: list[Path] = []
    if local_app:
        ms_pw = Path(local_app) / "ms-playwright"
        if ms_pw.exists():
            for exe in sorted(ms_pw.glob("chromium*/*/*.exe"), reverse=True):
                candidates.append(exe)
            for exe in sorted(ms_pw.glob("chromium*/*/*/*.exe"), reverse=True):
                candidates.append(exe)
    for cand in candidates:
        if cand.is_file():
            return str(cand)
    return None


def _ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def capture_showcase_screenshots(dashboard_url: str) -> list[Path]:
    """Capture 3 crisp Hi-DPI 1920x1080 PNG screenshots from the GuardNet dashboard."""
    DEMO_DIR.mkdir(parents=True, exist_ok=True)
    exe = find_chromium_executable()
    outputs: list[Path] = []

    with sync_playwright() as p:
        launch_kwargs: dict[str, object] = {"headless": True}
        if exe:
            launch_kwargs["executable_path"] = exe
        browser = p.chromium.launch(**launch_kwargs)

        # --- Shots 01 & 02: 1536x864 @ 1.25x = exact 1920x1080 Hi-DPI ---
        ctx1 = browser.new_context(
            viewport={"width": 1536, "height": 864},
            device_scale_factor=1.25,
        )
        page = ctx1.new_page()
        resp = page.goto(dashboard_url, wait_until="networkidle", timeout=30000)
        if resp is None or resp.status >= 400:
            raise RuntimeError(f"Failed to load dashboard {dashboard_url}: status={resp}")
        page.wait_for_selector("#kpi-grid .card")
        page.add_style_tag(
            content="::-webkit-scrollbar { display: none; } html { scrollbar-width: none; }"
        )
        page.wait_for_timeout(300)

        # 01: Hero KPIs (99.25% Honest, 0.00% Sybil/Lazy, Dual-Mechanism 70/30 + Top Charts)
        p1 = DEMO_DIR / "01_guardnet_overview_1920x1080.png"
        page.evaluate("window.scrollTo(0, 0)")
        page.wait_for_timeout(200)
        page.screenshot(path=str(p1), full_page=False)
        outputs.append(p1)

        # 02: 20-Tempo Yuma Emission Curves + Drand Validator Dividends + Residual-Cosine 0.9999 Table
        p2 = DEMO_DIR / "02_sybil_yuma_curves_1920x1080.png"
        page.evaluate(
            """() => {
                const chartSection = document.querySelector('section.grid-2');
                const tableSection = document.querySelector('section.card');
                if (chartSection && tableSection) {
                    const top = chartSection.getBoundingClientRect().top + window.scrollY;
                    const bottom = tableSection.getBoundingClientRect().bottom + window.scrollY;
                    const blockH = bottom - top;
                    const pad = Math.max(16, (window.innerHeight - blockH) / 2);
                    window.scrollTo(0, Math.max(0, top - pad));
                }
            }"""
        )
        page.wait_for_timeout(200)
        page.screenshot(path=str(p2), full_page=False)
        outputs.append(p2)
        ctx1.close()

        # --- Shot 03: 1280x720 @ 1.5x = exact 1920x1080 Hi-DPI (crisp Sandbox + Gamma/x402 + Footer) ---
        ctx2 = browser.new_context(
            viewport={"width": 1280, "height": 720},
            device_scale_factor=1.5,
        )
        page2 = ctx2.new_page()
        page2.goto(dashboard_url, wait_until="networkidle", timeout=30000)
        page2.wait_for_selector("#kpi-grid .card")
        page2.add_style_tag(
            content="::-webkit-scrollbar { display: none; } html { scrollbar-width: none; }"
        )
        page2.locator("#btn-sample-drift").click()
        page2.wait_for_timeout(120)
        page2.locator("button", has_text="Run GuardNet Defensive Audit").click()
        page2.wait_for_timeout(120)
        page2.evaluate(
            """() => {
                const sScans = document.getElementById('sl-scans');
                const sGamma = document.getElementById('sl-gamma');
                sScans.value = '3000000';
                sGamma.value = '65';
                updateEcon();
                const sections = document.querySelectorAll('section.grid-2');
                const bottomSection = sections[sections.length - 1];
                if (bottomSection) {
                    const top = bottomSection.getBoundingClientRect().top + window.scrollY - 26;
                    window.scrollTo(0, Math.max(0, top));
                }
            }"""
        )
        page2.wait_for_timeout(250)
        p3 = DEMO_DIR / "03_gamma_x402_sandbox_1920x1080.png"
        page2.screenshot(path=str(p3), full_page=False)
        outputs.append(p3)
        ctx2.close()

        browser.close()

    return outputs


TITLE_CARD_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1536px; height: 864px; overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
    background:
      radial-gradient(circle at 18% 22%, rgba(16, 185, 129, 0.20) 0%, transparent 42%),
      radial-gradient(circle at 82% 24%, rgba(56, 189, 248, 0.22) 0%, transparent 45%),
      radial-gradient(circle at 52% 88%, rgba(167, 139, 250, 0.14) 0%, transparent 48%),
      #070b17;
    color: #eef4ff;
    display: flex; flex-direction: column; justify-content: center; align-items: center;
    position: relative;
  }
  .grid-bg {
    position: absolute; inset: 0;
    background-image:
      linear-gradient(rgba(56, 189, 248, 0.05) 1px, transparent 1px),
      linear-gradient(90deg, rgba(56, 189, 248, 0.05) 1px, transparent 1px);
    background-size: 48px 48px;
    mask-image: radial-gradient(circle at center, black 35%, transparent 82%);
  }
  .hero {
    position: relative; z-index: 2; max-width: 1200px; text-align: center;
    padding: 0 40px 52px;
  }
  .pill-top {
    display: inline-flex; align-items: center; gap: 10px;
    padding: 8px 18px; border-radius: 999px;
    background: rgba(56, 189, 248, 0.12);
    border: 1px solid rgba(56, 189, 248, 0.38);
    color: #7dd3fc; font-size: 13px; font-weight: 700; letter-spacing: 0.08em;
    margin-bottom: 24px;
  }
  .dot-live {
    width: 9px; height: 9px; border-radius: 50%; background: #10b981;
    box-shadow: 0 0 12px #10b981;
  }
  h1 {
    font-size: 72px; font-weight: 800; letter-spacing: -0.03em; line-height: 1.05;
    background: linear-gradient(90deg, #f8fafc 0%, #38bdf8 52%, #10b981 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    margin-bottom: 14px;
  }
  .sub {
    font-size: 26px; font-weight: 500; color: #cbd5e1; margin-bottom: 12px;
  }
  .meta {
    font-size: 16px; color: #94a3b8; margin-bottom: 42px;
  }
  .meta strong { color: #e2e8f0; }
  .metrics {
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px;
    width: 1120px; margin: 0 auto;
  }
  .mcard {
    background: rgba(15, 23, 42, 0.82);
    border: 1px solid rgba(56, 189, 248, 0.24);
    border-radius: 16px; padding: 22px 18px; text-align: left;
    backdrop-filter: blur(8px);
    opacity: 0; transform: translateY(18px);
  }
  .mcard .mlab { font-size: 11.5px; text-transform: uppercase; letter-spacing: 0.07em; color: #94a3b8; }
  .mcard .mval { font-size: 36px; font-weight: 800; margin: 8px 0 4px; }
  .mcard .msub { font-size: 12.5px; color: #cbd5e1; }
  .c-em { color: #10b981; }
  .c-ro { color: #f43f5e; }
  .c-cy { color: #38bdf8; }
  .c-vi { color: #a78bfa; }
  .subbar {
    position: fixed; left: 0; right: 0; bottom: 0; height: 84px;
    background: linear-gradient(180deg, rgba(7,11,23,0) 0%, rgba(7,11,23,0.92) 22%, rgba(5,8,18,0.98) 100%);
    display: flex; align-items: center; justify-content: space-between;
    padding: 10px 36px 0; z-index: 20;
    border-top: 1px solid rgba(56,189,248,0.18);
  }
  .prog { position: absolute; top: 0; left: 0; height: 3px; background: linear-gradient(90deg, #38bdf8, #10b981); width: 0%; }
  .chap {
    padding: 5px 12px; border-radius: 999px; font-size: 11.5px; font-weight: 700; letter-spacing: 0.06em;
    background: rgba(16,185,129,0.16); color: #34d399; border: 1px solid rgba(16,185,129,0.4);
    white-space: nowrap;
  }
  .stext { font-size: 16.5px; color: #f1f5f9; font-weight: 500; text-align: center; flex: 1; padding: 0 24px; }
  .brand { font-size: 12px; color: #94a3b8; white-space: nowrap; font-weight: 600; }
</style>
</head>
<body>
  <div class="grid-bg"></div>
  <div class="hero" id="hero">
    <div class="pill-top"><span class="dot-live"></span> 2026 BITTENSOR GLOBAL HACKATHON · TRACK 1: BUILD A SUBNET</div>
    <h1>GuardNet</h1>
    <div class="sub">Bittensor v11 Dual-Mechanism AI-Agent &amp; MCP Policy Security Subnet</div>
    <div class="meta">Built by <strong>Webin Studio</strong> · Strictly Defensive · <strong>$0 Out-of-Pocket</strong> · MIT License</div>
    <div class="metrics">
      <div class="mcard" id="mc0">
        <div class="mlab">Honest Miner Share</div>
        <div class="mval c-em">99.25%</div>
        <div class="msub">20-Tempo Yuma Consensus · 0 false flags</div>
      </div>
      <div class="mcard" id="mc1">
        <div class="mlab">Sybil &amp; Lazy Share</div>
        <div class="mval c-ro">0.00%</div>
        <div class="msub">Hidden Canary + Residual Cosine (0.9999)</div>
      </div>
      <div class="mcard" id="mc2">
        <div class="mlab">v11 Dual-Mechanism</div>
        <div class="mval c-cy">70 / 30</div>
        <div class="msub">128 UIDs × 2 Mechs = 256 ≤ 256</div>
      </div>
      <div class="mcard" id="mc3">
        <div class="mlab">External Alpha Burn</div>
        <div class="mval c-vi">Gamma+x402</div>
        <div class="msub">btauth/1 + Base USDC · $0.002 / scan</div>
      </div>
    </div>
  </div>
  <div class="subbar">
    <div class="prog" id="prog"></div>
    <span class="chap" id="chap">01 / 06 · OVERVIEW</span>
    <div class="stext" id="stext">Meet GuardNet: a strictly defensive Bittensor v11 dual-mechanism subnet hardening AI agents &amp; MCP tool boundaries.</div>
    <span class="brand">GuardNet · Webin Studio</span>
  </div>
</body>
</html>
"""

CLOSING_CI_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    width: 1536px; height: 864px; overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
    background:
      radial-gradient(circle at 80% 15%, rgba(16, 185, 129, 0.18) 0%, transparent 45%),
      radial-gradient(circle at 18% 75%, rgba(56, 189, 248, 0.16) 0%, transparent 46%),
      #070b17;
    color: #eef4ff;
    padding: 36px 56px 104px;
    display: flex; flex-direction: column; justify-content: center;
  }
  .top {
    display: flex; justify-content: space-between; align-items: flex-end;
    border-bottom: 1px solid #233359; padding-bottom: 16px; margin-bottom: 22px;
  }
  .badge {
    display: inline-block; padding: 5px 12px; border-radius: 999px; font-size: 12px; font-weight: 700;
    background: rgba(16, 185, 129, 0.16); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.4);
    letter-spacing: 0.06em; margin-bottom: 8px;
  }
  h1 { font-size: 32px; font-weight: 800; letter-spacing: -0.02em; }
  .ci-pill {
    display: inline-flex; align-items: center; gap: 10px;
    padding: 10px 18px; border-radius: 12px;
    background: rgba(16, 185, 129, 0.14); border: 1px solid rgba(16, 185, 129, 0.45);
    color: #34d399; font-weight: 700; font-size: 14px;
  }
  .ci-dot { width: 10px; height: 10px; border-radius: 50%; background: #10b981; box-shadow: 0 0 10px #10b981; }
  .cols { display: grid; grid-template-columns: 1.32fr 1fr; gap: 22px; }
  .term {
    background: #0a0f1f; border: 1px solid #263862; border-radius: 14px; overflow: hidden;
    box-shadow: 0 18px 40px rgba(0,0,0,0.45);
  }
  .term-bar {
    background: #121b33; padding: 10px 16px; display: flex; align-items: center; gap: 8px;
    border-bottom: 1px solid #223156; font-size: 12px; color: #94a3b8;
  }
  .tdot { width: 10px; height: 10px; border-radius: 50%; }
  pre {
    padding: 16px 18px; font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 12.6px; line-height: 1.52; color: #dbeafe; white-space: pre-wrap;
  }
  .ok { color: #34d399; font-weight: 700; }
  .cy { color: #38bdf8; }
  .mu { color: #94a3b8; }
  .side { display: flex; flex-direction: column; gap: 16px; }
  .card {
    background: linear-gradient(180deg, #111a31 0%, #0d1427 100%);
    border: 1px solid #25345c; border-radius: 14px; padding: 18px 20px;
  }
  .card h2 { font-size: 16px; margin-bottom: 12px; color: #f8fafc; }
  .chk { list-style: none; display: grid; gap: 9px; font-size: 13.5px; color: #cbd5e1; }
  .chk li { display: flex; align-items: flex-start; gap: 9px; }
  .chk .tick { color: #10b981; font-weight: 800; }
  .urls { display: grid; gap: 9px; font-size: 12.5px; }
  .url-row {
    background: #090e1c; border: 1px solid #1e2d50; border-radius: 8px; padding: 8px 11px;
  }
  .url-lbl { font-size: 10.5px; text-transform: uppercase; letter-spacing: 0.06em; color: #94a3b8; margin-bottom: 2px; }
  .url-val { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; color: #38bdf8; font-size: 12px; }
  .subbar {
    position: fixed; left: 0; right: 0; bottom: 0; height: 84px;
    background: linear-gradient(180deg, rgba(7,11,23,0) 0%, rgba(7,11,23,0.92) 22%, rgba(5,8,18,0.98) 100%);
    display: flex; align-items: center; justify-content: space-between;
    padding: 10px 36px 0; z-index: 20;
    border-top: 1px solid rgba(56,189,248,0.18);
  }
  .prog { position: absolute; top: 0; left: 0; height: 3px; background: linear-gradient(90deg, #38bdf8, #10b981); width: 85%; }
  .chap {
    padding: 5px 12px; border-radius: 999px; font-size: 11.5px; font-weight: 700; letter-spacing: 0.06em;
    background: rgba(16,185,129,0.16); color: #34d399; border: 1px solid rgba(16,185,129,0.4);
    white-space: nowrap;
  }
  .stext { font-size: 16.5px; color: #f1f5f9; font-weight: 500; text-align: center; flex: 1; padding: 0 24px; }
  .brand { font-size: 12px; color: #94a3b8; white-space: nowrap; font-weight: 600; }
</style>
</head>
<body>
  <div class="top">
    <div>
      <span class="badge">OFFLINE REPRODUCIBLE · ZERO OUT-OF-POCKET · PRODUCTION READY</span>
      <h1>GuardNet — Test Suite, CI &amp; Bittensor v11 Verification</h1>
    </div>
    <div class="ci-pill"><span class="ci-dot"></span> GitHub Actions · GuardNet CI: PASSING</div>
  </div>
  <div class="cols">
    <div class="term">
      <div class="term-bar">
        <span class="tdot" style="background:#f43f5e;"></span>
        <span class="tdot" style="background:#f59e0b;"></span>
        <span class="tdot" style="background:#10b981;"></span>
        <span style="margin-left:8px;">webin-studio@guardnet — verification-pipeline</span>
      </div>
      <pre id="term-pre"><span class="cy">$</span> pytest -v
<span class="mu">tests/test_challenge_gen.py .......                         [ 17%]</span>
<span class="mu">tests/test_mechanisms.py .........                          [ 39%]</span>
<span class="mu">tests/test_miners.py .....                                  [ 51%]</span>
<span class="mu">tests/test_protocol.py ......                               [ 65%]</span>
<span class="mu">tests/test_services_manifest.py .....                       [ 78%]</span>
<span class="mu">tests/test_validator_simulation.py ....                     [ 87%]</span>
<span class="mu">tests/test_yuma_sim.py .....                                [100%]</span>
<span class="ok">====================== 41 passed in 2.48s ======================</span>

<span class="cy">$</span> python -c "import json; from guardnet.services_manifest import validate_services_manifest; assert not validate_services_manifest(json.load(open('services.json'))); print('services.json v11 schema OK')"
<span class="ok">services.json v11 schema OK</span>

<span class="cy">$</span> python scripts/simulate_incentives.py --tempos 20 --seed 202612
<span class="ok">Honest Emission: 99.25% | Lazy: 0.00% | Sybil: 0.00% | False Flags: 0</span>
<span class="ok">Drand Weight-Copier Clipped: 12.08% (&lt; 15% stake) | 20-Tempo Invariants PASS</span></pre>
    </div>
    <div class="side">
      <div class="card">
        <h2>Bittensor v11 Native Primitives Verified</h2>
        <ul class="chk">
          <li><span class="tick">✓</span><span><strong>Dual-Mechanism Yuma (70/30):</strong> <code>128 × 2 = 256 ≤ 256</code></span></li>
          <li><span class="tick">✓</span><span><strong>Drand Timelock Commit-Reveal:</strong> Neutralizes weight copying</span></li>
          <li><span class="tick">✓</span><span><strong>Collateral Slashing Hooks:</strong> Flags canary &amp; Sybil UIDs</span></li>
          <li><span class="tick">✓</span><span><strong>Native <code>set_service</code> Manifest:</strong> MCP + OpenAPI · Gamma + x402</span></li>
          <li><span class="tick">✓</span><span><strong>Testnet &amp; Localnet Runbook:</strong> <code>TESTNET_DEPLOY.md</code> + Docker Compose</span></li>
        </ul>
      </div>
      <div class="card">
        <h2>Public Submission Artifacts (Webin Studio)</h2>
        <div class="urls">
          <div class="url-row">
            <div class="url-lbl">GitHub Repository (MIT · Fresh Hackathon Code)</div>
            <div class="url-val">github.com/webinstudio-plugins/bittensor-guardnet-subnet</div>
          </div>
          <div class="url-row">
            <div class="url-lbl">Live Interactive Dashboard (GitHub Pages)</div>
            <div class="url-val">webinstudio-plugins.github.io/bittensor-guardnet-subnet/dashboard/</div>
          </div>
          <div class="url-row">
            <div class="url-lbl">Live Bittensor v11 services.json Manifest</div>
            <div class="url-val">webinstudio-plugins.github.io/bittensor-guardnet-subnet/services.json</div>
          </div>
        </div>
      </div>
    </div>
  </div>
  <div class="subbar">
    <div class="prog" id="prog"></div>
    <span class="chap" id="chap">06 / 06 · CI &amp; V11 VERIFIED</span>
    <div class="stext" id="stext">41/41 pytest tests pass, GitHub Actions CI is green, and the Bittensor v11 services.json manifest is live.</div>
    <span class="brand">GuardNet · Webin Studio</span>
  </div>
</body>
</html>
"""

OVERLAY_INJECT_JS = """() => {
  const style = document.createElement('style');
  style.textContent = `
    ::-webkit-scrollbar { display: none; }
    html { scrollbar-width: none; }
    body { padding-bottom: 112px !important; }
    #demo-subbar {
      position: fixed; left: 0; right: 0; bottom: 0; height: 84px;
      background: linear-gradient(180deg, rgba(7,11,23,0) 0%, rgba(7,11,23,0.92) 22%, rgba(5,8,18,0.98) 100%);
      display: flex; align-items: center; justify-content: space-between;
      padding: 10px 36px 0; z-index: 99998;
      border-top: 1px solid rgba(56,189,248,0.22);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Inter, sans-serif;
    }
    #demo-prog {
      position: absolute; top: 0; left: 0; height: 3px;
      background: linear-gradient(90deg, #38bdf8, #10b981); width: 0%;
    }
    #demo-chap {
      padding: 5px 12px; border-radius: 999px; font-size: 11.5px; font-weight: 700;
      letter-spacing: 0.06em; background: rgba(56,189,248,0.16); color: #7dd3fc;
      border: 1px solid rgba(56,189,248,0.42); white-space: nowrap;
    }
    #demo-stext {
      font-size: 16px; color: #f1f5f9; font-weight: 500;
      text-align: center; flex: 1; padding: 0 24px; line-height: 1.35;
    }
    #demo-brand { font-size: 12px; color: #94a3b8; white-space: nowrap; font-weight: 600; }
    #demo-cursor {
      position: fixed; left: -60px; top: -60px; width: 22px; height: 22px;
      border-radius: 50%; pointer-events: none; z-index: 99999;
      background: radial-gradient(circle, rgba(56,189,248,0.95) 0%, rgba(16,185,129,0.65) 55%, transparent 72%);
      box-shadow: 0 0 18px rgba(56,189,248,0.85), 0 0 0 2px rgba(255,255,255,0.85);
      transform: translate(-50%, -50%);
    }
    #demo-ripple {
      position: fixed; left: -60px; top: -60px; width: 12px; height: 12px;
      border-radius: 50%; pointer-events: none; z-index: 99997;
      border: 2.5px solid #38bdf8; opacity: 0;
      transform: translate(-50%, -50%);
    }
    .demo-highlight {
      box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.72), 0 0 24px rgba(56, 189, 248, 0.25) !important;
      border-color: #38bdf8 !important;
    }
  `;
  document.head.appendChild(style);
  const bar = document.createElement('div');
  bar.id = 'demo-subbar';
  bar.innerHTML = '<div id="demo-prog"></div><span id="demo-chap"></span><div id="demo-stext"></div><span id="demo-brand">GuardNet · Webin Studio</span>';
  document.body.appendChild(bar);
  const cur = document.createElement('div');
  cur.id = 'demo-cursor';
  document.body.appendChild(cur);
  const rip = document.createElement('div');
  rip.id = 'demo-ripple';
  document.body.appendChild(rip);
}"""


class FramePipe:
    """Pipes 1920x1080 PNG frames to ffmpeg to build a crisp 30fps H.264 yuv420p MP4."""

    def __init__(self, output_mp4: Path, fps: int = FPS) -> None:
        self.output_mp4 = output_mp4
        self.fps = fps
        self.frame_count = 0
        cmd = [
            "ffmpeg",
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-f",
            "image2pipe",
            "-vcodec",
            "png",
            "-framerate",
            str(fps),
            "-i",
            "-",
            "-f",
            "lavfi",
            "-i",
            "anullsrc=channel_layout=stereo:sample_rate=44100",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-profile:v",
            "high",
            "-level",
            "4.1",
            "-crf",
            "24",
            "-preset",
            "slow",
            "-g",
            str(fps * 2),
            "-c:a",
            "aac",
            "-b:a",
            "64k",
            "-movflags",
            "+faststart",
            "-shortest",
            str(output_mp4),
        ]
        self.proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)

    def write_frame(self, png_bytes: bytes, repeat: int = 1) -> None:
        assert self.proc.stdin is not None
        for _ in range(repeat):
            self.proc.stdin.write(png_bytes)
            self.frame_count += 1

    def close(self) -> None:
        if self.proc.stdin:
            self.proc.stdin.close()
        rc = self.proc.wait()
        if rc != 0:
            raise RuntimeError(f"ffmpeg exited with code {rc}")


def _set_bar(page: Page, chap: str, text: str, frame_idx: int) -> None:
    pct = min(100.0, (frame_idx / TOTAL_FRAMES) * 100.0)
    page.evaluate(
        """([chap, text, pct]) => {
            const p = document.getElementById('demo-prog') || document.getElementById('prog');
            const c = document.getElementById('demo-chap') || document.getElementById('chap');
            const s = document.getElementById('demo-stext') || document.getElementById('stext');
            if (p) p.style.width = pct.toFixed(2) + '%';
            if (c) c.textContent = chap;
            if (s) s.textContent = text;
        }""",
        [chap, text, pct],
    )


def _move_cursor(page: Page, x: float, y: float, ripple: float = 0.0) -> None:
    page.evaluate(
        """([x, y, r]) => {
            const cur = document.getElementById('demo-cursor');
            const rip = document.getElementById('demo-ripple');
            if (cur) { cur.style.left = x + 'px'; cur.style.top = y + 'px'; }
            if (rip) {
                if (r > 0) {
                    const sz = 16 + r * 44;
                    rip.style.left = x + 'px';
                    rip.style.top = y + 'px';
                    rip.style.width = sz + 'px';
                    rip.style.height = sz + 'px';
                    rip.style.opacity = String(Math.max(0, 1 - r));
                } else {
                    rip.style.opacity = '0';
                }
            }
        }""",
        [x, y, ripple],
    )


def _center_of(page: Page, selector: str) -> tuple[float, float]:
    box = page.locator(selector).first.bounding_box()
    assert box is not None, f"Element not found: {selector}"
    return (box["x"] + box["width"] / 2.0, box["y"] + box["height"] / 2.0)


def _slider_pos(page: Page, selector: str, ratio: float) -> tuple[float, float]:
    box = page.locator(selector).first.bounding_box()
    assert box is not None, f"Slider not found: {selector}"
    return (box["x"] + 8 + (box["width"] - 16) * ratio, box["y"] + box["height"] / 2.0)


def _emit_hold(pipe: FramePipe, page: Page, chap: str, text: str, frames: int, step: int = 6) -> None:
    """Hold a steady scene while smoothly advancing the bottom timeline bar."""
    remaining = frames
    while remaining > 0:
        chunk = min(step, remaining)
        _set_bar(page, chap, text, pipe.frame_count)
        png = page.screenshot(type="png", full_page=False)
        pipe.write_frame(png, repeat=chunk)
        remaining -= chunk


def _animate_cursor(
    pipe: FramePipe,
    page: Page,
    chap: str,
    text: str,
    start: tuple[float, float],
    end: tuple[float, float],
    frames: int,
    step: int = 2,
) -> tuple[float, float]:
    """Smoothly glide cursor from start to end over ``frames`` frames."""
    i = 0
    while i < frames:
        chunk = min(step, frames - i)
        u = _ease_in_out((i + chunk) / frames)
        x = start[0] + (end[0] - start[0]) * u
        y = start[1] + (end[1] - start[1]) * u
        _set_bar(page, chap, text, pipe.frame_count)
        _move_cursor(page, x, y, 0.0)
        pipe.write_frame(page.screenshot(type="png", full_page=False), repeat=chunk)
        i += chunk
    return end


def _animate_click(
    pipe: FramePipe,
    page: Page,
    chap: str,
    text: str,
    pos: tuple[float, float],
    click_fn,
    ripple_frames: int = 12,
) -> None:
    """Trigger click callback and render crisp ripple pulse."""
    click_fn()
    for i in range(0, ripple_frames, 2):
        r = (i + 2) / ripple_frames
        _set_bar(page, chap, text, pipe.frame_count)
        _move_cursor(page, pos[0], pos[1], r)
        pipe.write_frame(page.screenshot(type="png", full_page=False), repeat=2)
    _move_cursor(page, pos[0], pos[1], 0.0)


def _animate_scroll(
    pipe: FramePipe,
    page: Page,
    chap: str,
    text: str,
    y_start: float,
    y_end: float,
    frames: int,
    step: int = 2,
) -> float:
    i = 0
    while i < frames:
        chunk = min(step, frames - i)
        u = _ease_in_out((i + chunk) / frames)
        y = y_start + (y_end - y_start) * u
        page.evaluate("y => window.scrollTo(0, y)", y)
        _set_bar(page, chap, text, pipe.frame_count)
        pipe.write_frame(page.screenshot(type="png", full_page=False), repeat=chunk)
        i += chunk
    return y_end


def generate_walkthrough_video(dashboard_url: str) -> Path:
    """Record the smooth 68-second 1920x1080 30fps H.264 walkthrough MP4."""
    DEMO_DIR.mkdir(parents=True, exist_ok=True)
    out_mp4 = DEMO_DIR / "guardnet_demo_1080p.mp4"
    exe = find_chromium_executable()

    with sync_playwright() as p:
        launch_kwargs: dict[str, object] = {"headless": True}
        if exe:
            launch_kwargs["executable_path"] = exe
        browser = p.chromium.launch(**launch_kwargs)
        ctx = browser.new_context(
            viewport={"width": 1536, "height": 864},
            device_scale_factor=1.25,
        )
        page = ctx.new_page()
        pipe = FramePipe(out_mp4, fps=FPS)

        try:
            # =====================================================================
            # SCENE 1 (0.0s - 7.0s, 210 frames): Broadcast Title Card
            # =====================================================================
            chap1 = "01 / 06 · OVERVIEW"
            txt1 = (
                "Meet GuardNet: a strictly defensive Bittensor v11 dual-mechanism subnet "
                "securing AI agents & MCP tool boundaries at $0 out-of-pocket."
            )
            page.set_content(TITLE_CARD_HTML, wait_until="load")
            # Smooth staggered card entrance (42 frames = 1.4s)
            for i in range(0, 42, 2):
                prog = (i + 2) / 42.0
                page.evaluate(
                    """p => {
                        for (let k = 0; k < 4; k++) {
                            const el = document.getElementById('mc' + k);
                            const local = Math.max(0, Math.min(1, (p - k * 0.14) / 0.48));
                            const ease = local * local * (3 - 2 * local);
                            el.style.opacity = ease.toFixed(3);
                            el.style.transform = `translateY(${((1 - ease) * 18).toFixed(1)}px)`;
                        }
                    }""",
                    prog,
                )
                _set_bar(page, chap1, txt1, pipe.frame_count)
                pipe.write_frame(page.screenshot(type="png", full_page=False), repeat=2)
            _emit_hold(pipe, page, chap1, txt1, frames=168)

            # =====================================================================
            # SCENE 2 (7.0s - 17.0s, 300 frames): Live Dashboard Hero KPIs
            # =====================================================================
            chap2 = "02 / 06 · HERO KPIs"
            txt2a = (
                "Across 20 Yuma Consensus tempos (3 validators, 6 miner archetypes), "
                "calibrated honest miners capture 99.25% of total emissions."
            )
            txt2b = (
                "Lazy freeloaders & Sybil clones drop to 0.00% with zero false flags — "
                "enforcing Bittensor v11's 128 × 2 = 256 ≤ 256 Yuma invariant."
            )
            page.goto(dashboard_url, wait_until="networkidle", timeout=30000)
            page.wait_for_selector("#kpi-grid .card")
            page.evaluate(OVERLAY_INJECT_JS)
            page.evaluate("window.scrollTo(0, 0)")

            kpi_centers = [
                _center_of(page, f"#kpi-grid .card:nth-child({idx})")
                for idx in range(1, 6)
            ]
            cur = (240.0, 240.0)
            # Highlight KPI 1 (99.25% Honest)
            page.evaluate(
                "document.querySelector('#kpi-grid .card:nth-child(1)').classList.add('demo-highlight')"
            )
            cur = _animate_cursor(pipe, page, chap2, txt2a, cur, kpi_centers[0], frames=24)
            _emit_hold(pipe, page, chap2, txt2a, frames=114)

            # Sweep to KPI 2 & 3 (0.00% Lazy & 0.00% Sybil) + KPI 5 (0 False Flags)
            page.evaluate(
                """() => {
                    document.querySelectorAll('#kpi-grid .card').forEach(c => c.classList.remove('demo-highlight'));
                    document.querySelector('#kpi-grid .card:nth-child(2)').classList.add('demo-highlight');
                    document.querySelector('#kpi-grid .card:nth-child(3)').classList.add('demo-highlight');
                }"""
            )
            cur = _animate_cursor(pipe, page, chap2, txt2b, cur, kpi_centers[2], frames=26)
            _emit_hold(pipe, page, chap2, txt2b, frames=66)
            page.evaluate(
                """() => {
                    document.querySelectorAll('#kpi-grid .card').forEach(c => c.classList.remove('demo-highlight'));
                    document.querySelector('#kpi-grid .card:nth-child(5)').classList.add('demo-highlight');
                }"""
            )
            cur = _animate_cursor(pipe, page, chap2, txt2b, cur, kpi_centers[4], frames=24)
            _emit_hold(pipe, page, chap2, txt2b, frames=46)
            page.evaluate(
                "document.querySelectorAll('#kpi-grid .card').forEach(c => c.classList.remove('demo-highlight'))"
            )

            # =====================================================================
            # SCENE 3 (17.0s - 30.0s, 390 frames): 20-Tempo Curves, Drand & Anti-Sybil
            # =====================================================================
            chap3 = "03 / 06 · YUMA & ANTI-SYBIL"
            txt3a = (
                "Drand Timelock Commit-Reveal clips the weight-copying validator to 12.08% "
                "(< 15% stake), while mechid 0 (70%) and mechid 1 (30%) co-evolve."
            )
            txt3b = (
                "Even with F1 = 1.00 and ±0.004 jitter, Residual-Vector Cosine (0.9999) "
                "zeroes SybilCloneA & SybilCloneB to 0.00% and flags collateral."
            )
            scroll_mid = page.evaluate(
                """() => {
                    const chartSection = document.querySelector('section.grid-2');
                    return Math.max(0, chartSection.getBoundingClientRect().top + window.scrollY - 18);
                }"""
            )
            _move_cursor(page, -60, -60, 0.0)
            cur_scroll = _animate_scroll(pipe, page, chap3, txt3a, 0.0, scroll_mid, frames=36)

            drand_pos = _center_of(page, "#validator-bars")
            cur = _animate_cursor(pipe, page, chap3, txt3a, (560.0, 220.0), drand_pos, frames=28)
            _emit_hold(pipe, page, chap3, txt3a, frames=116)

            # Highlight Sybil rows (rows 4 & 5) in miner table
            page.evaluate(
                """() => {
                    const rows = document.querySelectorAll('#miner-table tbody tr');
                    if (rows[3]) rows[3].style.background = 'rgba(244, 63, 94, 0.14)';
                    if (rows[4]) rows[4].style.background = 'rgba(244, 63, 94, 0.14)';
                }"""
            )
            sybil_row_pos = _center_of(page, "#miner-table tbody tr:nth-child(4)")
            cur = _animate_cursor(pipe, page, chap3, txt3b, cur, sybil_row_pos, frames=28)
            _emit_hold(pipe, page, chap3, txt3b, frames=182)
            page.evaluate(
                "document.querySelectorAll('#miner-table tbody tr').forEach(r => r.style.background = '')"
            )

            # =====================================================================
            # SCENE 4 (30.0s - 45.0s, 450 frames): Live Interactive Firewall Sandbox
            # =====================================================================
            chap4 = "04 / 06 · LIVE SANDBOX"
            txt4a = (
                "Sandbox Test 1 — Invisible Unicode Tag smuggling (U+E0000): "
                "instantly flags 20 hidden tag codepoints (POLICY_VIOLATION, p = 0.96)."
            )
            txt4b = (
                "Sandbox Test 2 — MCP Tool Permission Drift: catches read_only manifests "
                "secretly declaring fs:write:* scopes and unrestricted egress."
            )
            txt4c = (
                "Sandbox Test 3 — Hard-Negative Audit Prose: classifies defensive policy "
                "docs as BENIGN_COMPLIANT (p = 0.04) with zero false-positive fatigue."
            )
            scroll_bot = page.evaluate(
                """() => {
                    const secs = document.querySelectorAll('section.grid-2');
                    const bot = secs[secs.length - 1];
                    return Math.max(0, bot.getBoundingClientRect().top + window.scrollY - 28);
                }"""
            )
            _move_cursor(page, -60, -60, 0.0)
            cur_scroll = _animate_scroll(pipe, page, chap4, txt4a, cur_scroll, scroll_bot, frames=36)

            btn_uni = _center_of(page, "#btn-sample-unicode")
            btn_drift = _center_of(page, "#btn-sample-drift")
            btn_hard = _center_of(page, "#btn-sample-hardneg")
            btn_run = _center_of(page, "button:has-text('Run GuardNet Defensive Audit')")

            # Test 1: Unicode Tag
            cur = _animate_cursor(pipe, page, chap4, txt4a, (620.0, 260.0), btn_uni, frames=22)
            _animate_click(pipe, page, chap4, txt4a, btn_uni, lambda: page.locator("#btn-sample-unicode").click())
            cur = _animate_cursor(pipe, page, chap4, txt4a, cur, btn_run, frames=18)
            _animate_click(pipe, page, chap4, txt4a, btn_run, lambda: page.locator("button", has_text="Run GuardNet Defensive Audit").click())
            _emit_hold(pipe, page, chap4, txt4a, frames=62)

            # Test 2: MCP Permission Drift
            cur = _animate_cursor(pipe, page, chap4, txt4b, cur, btn_drift, frames=22)
            _animate_click(pipe, page, chap4, txt4b, btn_drift, lambda: page.locator("#btn-sample-drift").click())
            _emit_hold(pipe, page, chap4, txt4b, frames=116)

            # Test 3: Hard-Negative Benign
            cur = _animate_cursor(pipe, page, chap4, txt4c, cur, btn_hard, frames=22)
            _animate_click(pipe, page, chap4, txt4c, btn_hard, lambda: page.locator("#btn-sample-hardneg").click())
            _emit_hold(pipe, page, chap4, txt4c, frames=116)

            # =====================================================================
            # SCENE 5 (45.0s - 56.0s, 330 frames): Gamma + x402 Alpha-Burn Calculator
            # =====================================================================
            chap5 = "05 / 06 · ALPHA-BURN ECONOMICS"
            txt5a = (
                "Published via btcli tx set-service: enterprise MCP/OpenAPI scans ($0.002) "
                "settle on Bittensor Gamma (btauth/1) & x402 Base USDC."
            )
            txt5b = (
                "Dragging Monthly Scans from 1M to 5M scales gross B2B demand to $10,000/mo "
                "and direct Subnet Alpha burn to $7,000/mo."
            )
            txt5c = (
                "At 75% Bittensor Gamma adoption, GuardNet burns $8,125/mo ($97,500/yr) in "
                "Subnet Alpha — sustaining incentives beyond TAO emissions."
            )
            # Ratio helpers for sliders
            # sl-scans: min=100000, max=10000000
            r_scans_1m = (1_000_000 - 100_000) / (10_000_000 - 100_000)
            r_scans_5m = (5_000_000 - 100_000) / (10_000_000 - 100_000)
            # sl-gamma: min=10, max=90
            r_gamma_60 = (60 - 10) / (90 - 10)
            r_gamma_75 = (75 - 10) / (90 - 10)

            s_start = _slider_pos(page, "#sl-scans", r_scans_1m)
            cur = _animate_cursor(pipe, page, chap5, txt5a, cur, s_start, frames=26)
            _emit_hold(pipe, page, chap5, txt5a, frames=54)

            # Smooth live drag of Monthly Firewall Scans: 1,000,000 -> 5,000,000 (48 frames = 1.6s)
            for i in range(0, 48, 2):
                u = _ease_in_out((i + 2) / 48.0)
                val = int(round((1_000_000 + 4_000_000 * u) / 100_000) * 100_000)
                ratio = (val - 100_000) / (10_000_000 - 100_000)
                pos = _slider_pos(page, "#sl-scans", ratio)
                page.evaluate(
                    "v => { const el = document.getElementById('sl-scans'); el.value = String(v); updateEcon(); }",
                    val,
                )
                _set_bar(page, chap5, txt5b, pipe.frame_count)
                _move_cursor(page, pos[0], pos[1], 0.0)
                pipe.write_frame(page.screenshot(type="png", full_page=False), repeat=2)
                cur = pos
            _emit_hold(pipe, page, chap5, txt5b, frames=60)

            # Move cursor to Gamma Share slider & drag 60% -> 75%
            g_start = _slider_pos(page, "#sl-gamma", r_gamma_60)
            cur = _animate_cursor(pipe, page, chap5, txt5c, cur, g_start, frames=18)
            for i in range(0, 30, 2):
                u = _ease_in_out((i + 2) / 30.0)
                val = int(round((60 + 15 * u) / 5) * 5)
                ratio = (val - 10) / (90 - 10)
                pos = _slider_pos(page, "#sl-gamma", ratio)
                page.evaluate(
                    "v => { const el = document.getElementById('sl-gamma'); el.value = String(v); updateEcon(); }",
                    val,
                )
                _set_bar(page, chap5, txt5c, pipe.frame_count)
                _move_cursor(page, pos[0], pos[1], 0.0)
                pipe.write_frame(page.screenshot(type="png", full_page=False), repeat=2)
                cur = pos
            _emit_hold(pipe, page, chap5, txt5c, frames=94)

            # =====================================================================
            # SCENE 6 (56.0s - 68.0s, remaining frames to 2040): Terminal & CI Card
            # =====================================================================
            chap6 = "06 / 06 · CI & V11 VERIFIED"
            txt6a = (
                "100% offline reproducible: 41/41 pytest tests pass, GitHub Actions GuardNet CI "
                "is GREEN, and services.json is live on GitHub Pages."
            )
            txt6b = (
                "GuardNet by Webin Studio — Ready for Bittensor v11 Testnet registration "
                "and real-world AI-agent firewall deployment. Thank you!"
            )
            page.set_content(CLOSING_CI_HTML, wait_until="load")
            rem_total = max(240, TOTAL_FRAMES - pipe.frame_count)
            part_a = rem_total // 2
            part_b = rem_total - part_a
            _emit_hold(pipe, page, chap6, txt6a, frames=part_a)
            _emit_hold(pipe, page, chap6, txt6b, frames=part_b)

        finally:
            pipe.close()
            ctx.close()
            browser.close()

    return out_mp4


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate GuardNet screenshots and 1080p demo video.")
    parser.add_argument(
        "--live-url",
        default=None,
        help="Optional live dashboard URL (default: serve local dashboard/ so latest edits match GitHub Pages).",
    )
    parser.add_argument("--screenshots-only", action="store_true")
    parser.add_argument("--video-only", action="store_true")
    args = parser.parse_args()

    if args.live_url:
        if not args.video_only:
            for p in capture_showcase_screenshots(args.live_url):
                print(f"Screenshot: {p} ({p.stat().st_size:,} bytes)")
        if not args.screenshots_only:
            mp4 = generate_walkthrough_video(args.live_url)
            print(f"Video: {mp4} ({mp4.stat().st_size:,} bytes)")
    else:
        with serve_repo_locally() as local_url:
            if not args.video_only:
                for p in capture_showcase_screenshots(local_url):
                    print(f"Screenshot: {p} ({p.stat().st_size:,} bytes)")
            if not args.screenshots_only:
                mp4 = generate_walkthrough_video(local_url)
                print(f"Video: {mp4} ({mp4.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
