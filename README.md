# GuardNet — Decentralized Defensive AI-Agent & MCP Policy Classification Subnet (Bittensor v11)

[![CI](https://github.com/webinstudio-plugins/bittensor-guardnet-subnet/actions/workflows/ci.yml/badge.svg)](https://github.com/webinstudio-plugins/bittensor-guardnet-subnet/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)
[![Bittensor](https://img.shields.io/badge/Bittensor-v11%20Dual--Mechanism-0ea5e9.svg)](TESTNET_DEPLOY.md)

**GuardNet** is Webin Studio's **Track 1: Build a Subnet** submission for the **2026 Bittensor Global Hackathon**. It implements a strictly defensive, zero-out-of-pocket Bittensor v11 dual-mechanism subnet that continuously hardens AI-agent prompt boundaries and Model Context Protocol (MCP) tool configurations through calibrated multi-miner competition and co-evolutionary synthetic edge-case benchmarking.

- **Live Interactive Dashboard:** https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/dashboard/
- **Live Bittensor v11 `services.json`:** https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/services.json
- **1080p Walkthrough Video:** [`demo/guardnet_demo_1080p.mp4`](demo/guardnet_demo_1080p.mp4) ([Direct Web Playback](https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/demo/guardnet_demo_1080p.mp4))
- **Judge & HackQuest Dossier:** [`HACKQUEST_SUBMISSION.md`](HACKQUEST_SUBMISSION.md) · [`MECHANISM.md`](MECHANISM.md) · [`TESTNET_DEPLOY.md`](TESTNET_DEPLOY.md)

---

## Live Dashboard Showcase & 1080p Walkthrough

> **Watch the 68-second 1080p Subtitled Walkthrough:** [`demo/guardnet_demo_1080p.mp4`](demo/guardnet_demo_1080p.mp4) ([Play on GitHub Pages](https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/demo/guardnet_demo_1080p.mp4))

### 1. Hero KPIs & Dual-Mechanism 70/30 Overview (`99.25%` Honest Share, `0.00%` Sybil/Lazy)
![GuardNet Overview — Hero KPIs and Dual-Mechanism 70/30 Split](demo/01_guardnet_overview_1920x1080.png)

### 2. 20-Tempo Yuma Emission Curves, Drand Dividends & Residual-Cosine (`0.9999`) Anti-Sybil Telemetry
![GuardNet 20-Tempo Yuma Curves and Anti-Sybil Telemetry](demo/02_sybil_yuma_curves_1920x1080.png)

### 3. Live Interactive Defensive Firewall Sandbox & Gamma (`btauth/1`) + x402 Alpha-Burn Calculator
![GuardNet Interactive Firewall Sandbox and Gamma x402 Economics](demo/03_gamma_x402_sandbox_1920x1080.png)

---

## Architecture Overview

```mermaid
flowchart LR
    subgraph V["Bittensor v11 Validators (Drand Timelock Commit-Reveal)"]
        CG["Metamorphic Defensive<br/>Challenge Generator<br/>(Unicode Tags · MCP Drift ·<br/>Policy Boundary · Hard Negs)"]
        SC["Dual-Mechanism Scorer<br/>Canary Gate + Residual-Cosine<br/>Anti-Sybil + EMA"]
        YU["Yuma Consensus<br/>(128 UIDs × 2 Mechs ≤ 256)"]
    end

    subgraph M0["mechid 0 (70% Emission) — Defensive Classifiers"]
        E0["HonestEnsemble Miner<br/>(Calibrated TF-IDF + Structural LogReg)"]
        H1["HonestHeuristic Miner<br/>(<2ms Rule/Unicode Baseline)"]
        ADV["Adversarial Test Miners<br/>(Lazy · Sybil Clones · 520ms Proxy)"]
    end

    subgraph M1["mechid 1 (30% Emission) — Edge-Case Synthesizers"]
        SYN["Verified Synthetic Boundary<br/>Fixture Generators"]
    end

    subgraph REV["External Demand (btcli tx set-service)"]
        MCP["MCP + OpenAPI Firewall<br/>$0.002 / scan"]
        GAM["Bittensor Gamma (btauth/1)<br/>→ Direct Subnet Alpha Burn"]
        X402["x402 Base USDC Settlement"]
    end

    CG -->|"PolicyAuditSynapse + Hidden Canaries"| M0
    M0 -->|"Calibrated Probs + Latency"| SC
    SC -->|"RedTeamEvalSynapse"| M1
    M1 -->|"Verified Novel Edge Cases"| CG
    SC -->|"Drand Commit-Reveal Weights"| YU
    YU -->|"Aggregated Consensus Firewall"| MCP
    MCP --> GAM
    MCP --> X402
```

---

## 20-Tempo Economic & Anti-Gaming Simulation Results

Reproduced deterministically via `python scripts/simulate_incentives.py --tempos 20 --seed 202612` (`3` staked validators including a Drand-delayed weight copier, `6` miner archetypes, `36` metamorphic challenges + `4` hidden canaries per tempo):

| UID | Miner | Archetype | Mean F1 | Mean Brier | Mean Latency | Peer Res. Cos | Canary Pass | Sybil Flags | `mechid 0` (70%) | `mechid 1` (30%) | **Total Emission** |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | **HonestEnsemble** | `honest_ensemble` | `1.0000` | `0.0009` | `~4.4 ms` | `0.4616` | `100%` | `0%` | `52.08%` | `50.76%` | **`51.69%`** |
| `1` | **HonestHeuristic** | `honest_heuristic` | `0.8664` | `0.0926` | `<2.0 ms` | `0.8458` | `100%` | `0%` | `47.07%` | `48.71%` | **`47.56%`** |
| `2` | **LazyConstant** | `adversarial_lazy` | `0.6700` | `0.2500` | `0.40 ms` | `0.0000` | `0%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** |
| `3` | **SybilCloneA** | `adversarial_sybil` | `1.0000` | `0.0383` | `1.40 ms` | `0.9999` | `100%` | `100%` | `0.00%` | `0.00%` | **`0.00%`** |
| `4` | **SybilCloneB** | `adversarial_sybil` | `1.0000` | `0.0383` | `1.40 ms` | `0.9999` | `100%` | `100%` | `0.00%` | `0.00%` | **`0.00%`** |
| `5` | **HighLatencyProxy** | `degraded_high_latency` | `1.0000` | `0.0214` | `520.95 ms` | `0.8637` | `100%` | `0%` | `0.85%` | `0.53%` | **`0.75%`** |

### Key Mathematical Takeaways
- **Honest calibrated miners capture `99.25%` of total emissions** with **`0`** false-positive Sybil flags.
- **Lazy freeloaders (`UID 2`)** are zeroed to **`0.00%`** on Tempo 1 by the **Hidden Canary Gate** and flagged for Bittensor v11 registration collateral slashing.
- **Sybil clone clusters (`UID 3` & `UID 4`)** pass all canaries (`F1 = 1.0`) and inject `±0.004` jitter to evade exact-hash matching — yet our **Residual-Vector Cosine Similarity Gate** (`cos(p_i - y, p_j - y) = 0.9999`) crushes BOTH clones to **`0.00%`**.
- **Weight-copying validator (`15%` stake)** forced behind Drand Timelock Commit-Reveal is clipped by Yuma Consensus to **`12.08%`** dividends while honest independent validators (`50%` & `35%` stake) earn **`51.86%`** and **`36.06%`**.

---

## Bittensor v11 Native Primitives Implemented

1. **Multi-Mechanism Subnet (`set_mechanism_count=2`, `max_allowed_uids=128`):** Enforces `128 × 2 = 256 ≤ 256` with independent bond matrices and `70/30` emission splits (`guardnet/yuma_sim.py`, `guardnet/config.py`).
2. **Drand Timelock Commit-Reveal (`commit_weights` / `reveal_weights`):** Prevents validator weight-copying and selective-reveal exploits (`guardnet/mechanisms.py`).
3. **Registration Collateral Slashing Hooks (`add_collateral` / `set_min_collateral`):** Flags canary-failing and Sybil-cloned UIDs on every tempo (`guardnet/mechanisms.py`).
4. **Native On-Chain `set_service` Manifest (`services.json`):** Declares both `mcp` & `openapi` endpoints with dual **`Gamma` (`btauth/1`)** + **`x402` Base USDC** payment rails (`guardnet/services_manifest.py`, `services.json`).

---

## Quick Start (`$0` Out-of-Pocket, Offline Reproducible)

```bash
# 1. Install dependencies (Python 3.11+ / uv)
uv venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\Activate.ps1
uv pip install -e ".[dev]"

# 2. Run full unit & anti-gaming test suite (41 tests)
pytest -v

# 3. Reproduce the 20-tempo multi-validator Yuma tournament
python scripts/simulate_incentives.py --tempos 20 --seed 202612

# 4. Run standalone async validator demo
python scripts/run_validator_demo.py --tempos 5

# 5. Open the zero-cost interactive dashboard
# Open dashboard/index.html directly in any browser (or serve via GitHub Pages)
```

For live Bittensor v11 Testnet registration (`NetUID`) and `subtensor-localnet` Docker Compose instructions, see **[TESTNET_DEPLOY.md](TESTNET_DEPLOY.md)** and **[MECHANISM.md](MECHANISM.md)**.

---

## Go-To-Market & Sustainability Pitch (Bitstarter / Track 1)

- **Target Market:** Every enterprise engineering org deploying MCP-enabled coding agents (VS Code, JetBrains, Cursor, CI/CD bots) needs low-latency (`<15 ms`), zero-false-positive policy scanning before tool invocation.
- **Distribution Wedge:** Instant drop-in MCP middleware & OpenAPI CI lint action priced at **`$0.002/scan`** — zero vendor lock-in, pay-as-you-go via **Bittensor `Gamma` (`btauth/1`)** or **`x402` Base USDC**.
- **Subnet Alpha Flywheel:** At `1,000,000` scans/month (`$2,000/mo` gross), 60% Gamma adoption + 25% x402 buyback-burn generates **`$1,400/mo` direct Subnet Alpha burn** — scaling linearly with real B2B API consumption rather than relying solely on TAO emissions.

---

## Transparent Prior-Work Disclosure (HackQuest Compliance)

In strict compliance with the **2026 Bittensor Global Hackathon** rules:
- **Prior Work by Webin Studio:** Webin Studio previously published standalone IDE security extensions (`webin-mcp-guard` for VS Code, `AgentShield` for JetBrains) and operates an `x402` MCP gateway (`webinstudio-x402-mcp-gateway.thenthenthen.workers.dev`).
- **100% Fresh Hackathon Codebase:** All code in this repository — including the GuardNet Bittensor v11 Synapse protocol (`guardnet/protocol.py`), dual-mechanism incentive engine (`guardnet/mechanisms.py`), residual-cosine anti-Sybil & hidden canary defenses, metamorphic defensive benchmark generator (`guardnet/challenge_gen.py`), Yuma Consensus simulator (`guardnet/yuma_sim.py`), pure-NumPy calibrated reference miners (`guardnet/miners/`), async validator (`guardnet/validator.py`), v11 `services.json` integration, interactive dashboard, and `pytest` suite — was freshly authored from scratch for this hackathon.

---

## Strictly Defensive Scope

GuardNet is an exclusively **defensive** AI-safety & configuration-compliance benchmark subnet. All fixtures are benign synthetic test strings and RFC 2606 `.example.invalid` placeholders; the repository never generates or executes real exploit payloads against third-party systems.

---

## Repository Layout

- `guardnet/config.py` — Bittensor v11 configuration & `max_allowed_uids * mechanism_count <= 256` validator
- `guardnet/protocol.py` — `PolicyAuditSynapse`, `RedTeamEvalSynapse`, `MechanismWeights` + optional live `bt.Synapse` bridge
- `guardnet/challenge_gen.py` — Deterministic metamorphic defensive benchmark generator & canonical fixture verifier
- `guardnet/mechanisms.py` — Dual-mechanism scorer, hidden canaries, residual-cosine Sybil penalty, Drand commit-reveal, EMA
- `guardnet/yuma_sim.py` — Multi-mechanism Yuma Consensus simulator (clipping, bonds, dividends, 70/30 split)
- `guardnet/miners/` — `EnsembleMiner`, `HeuristicMiner`, and adversarial test miners (`LazyConstant`, `RandomNoise`, `SybilClone`, `HighLatency`)
- `guardnet/validator.py` — Async validator loop & JSON telemetry exporter
- `guardnet/services_manifest.py` & `services.json` — Bittensor v11 `set_service` manifest & Gamma/x402 Alpha-burn calculator
- `scripts/simulate_incentives.py` — Reproducible 20-tempo tournament generator
- `scripts/generate_demo_media.py` — Headless Playwright + ffmpeg pipeline generating 1080p PNGs & walkthrough MP4
- `dashboard/index.html` — Zero-cost interactive static visualization & sandbox dashboard
- `demo/` — 3 Hi-DPI `1920×1080` showcase screenshots + `guardnet_demo_1080p.mp4` walkthrough video
- `HACKQUEST_SUBMISSION.md` — Complete judge-ready Track 1 HackQuest submission dossier
- `tests/` — Comprehensive `pytest` suite (41 tests) covering protocol, challenges, anti-gaming, Yuma consensus, miners, manifest, and end-to-end simulation
