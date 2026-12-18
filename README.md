# GuardNet — Decentralized Defensive AI-Agent & MCP Policy Classification Subnet (Bittensor v11)

[![CI](https://github.com/webinstudio-plugins/bittensor-guardnet-subnet/actions/workflows/ci.yml/badge.svg)](https://github.com/webinstudio-plugins/bittensor-guardnet-subnet/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)
[![Bittensor](https://img.shields.io/badge/Bittensor-v11%20Dual--Mechanism%20Yuma2-10b981.svg)](MECHANISM.md)
[![Live Mission Control](https://img.shields.io/badge/Live%20Simulator-GitHub%20Pages-0ea5e9.svg)](https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/)

**GuardNet** is Webin Studio's **Track 1: Build a Subnet** submission for the **2026 Bittensor Global Hackathon**. It implements a strictly defensive, zero-out-of-pocket **Bittensor v11 Dual-Mechanism Subnet (`70/30` Yuma2)** that continuously hardens AI-agent prompt boundaries, SSRF/DLP egress controls, and Model Context Protocol (MCP) tool configurations through game-theoretically hardened multi-miner competition and co-evolutionary synthetic edge-case benchmarking.

- **Live Interactive Mission Control & Yuma2 Simulator:** https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/
- **Dashboard Route Parity:** https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/dashboard/
- **Live 50-Epoch Exported Proof JSON:** https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/reports/simulation_report.json
- **Live Bittensor v11 `services.json`:** https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/services.json
- **1080p Walkthrough Video:** [`demo/guardnet_demo_1080p.mp4`](demo/guardnet_demo_1080p.mp4) ([Direct Web Playback](https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/demo/guardnet_demo_1080p.mp4))
- **Judge Dossier & Specs:** [`MECHANISM.md`](MECHANISM.md) · [`HACKQUEST_SUBMISSION.md`](HACKQUEST_SUBMISSION.md) · [`TESTNET_DEPLOY.md`](TESTNET_DEPLOY.md)

---

## Live Mission Control Showcase (GitHub Pages — 1440×900)

### 1. Mission Control Hero, 6-Layer Anti-Gaming Architecture & Headline KPIs (`99.95%` Honest TAO Capture)
![GuardNet Mission Control Hero — 6-Layer Anti-Gaming Architecture and KPIs](docs/screenshots/01_mission_control_hero.png)

### 2. 50-Epoch Yuma2 Emission Trajectories, Drand Commit-Reveal & Collusion Stress-Test
![GuardNet 50-Epoch Yuma2 Emission Curves and Validator Consensus Stress-Test](docs/screenshots/02_yuma_adversarial_curves.png)

### 3. Live Multi-Miner Threat-Scoring Playground (6 Threat Classes) & Gamma (`btauth/1`) + x402 Alpha-Burn Calculator
![GuardNet Live Interactive Threat Playground and Gamma x402 Economics](docs/screenshots/03_live_miner_playground.png)

---

## Architecture & Six-Layer Anti-Gaming Defense

```mermaid
flowchart LR
    subgraph V["Bittensor v11 Validators (Drand Timelock Commit-Reveal · Per-Miner Permutation)"]
        CG["Procedural Metamorphic Generator<br/>(6 Violation Classes + Hard Negatives)<br/>Wire Category Blinding + Nonce/Expiry"]
        SC["6-Layer Dual-Mechanism Scorer<br/>Hidden Canaries · MCC + Cost-Brier ·<br/>Validator RTT Spoof Guard ·<br/>Class-Conditional Residual Anti-Sybil"]
        YU["Yuma2 Consensus<br/>(128 UIDs × 2 Mechs ≤ 256 · κ=0.50)"]
    end

    subgraph M0["mechid 0 (70% Emission) — Calibrated Defensive Classifiers"]
        E0["UID 0 HonestEnsemble<br/>(Hashed TF-IDF + Structural LogReg)"]
        B1["UID 1 HonestBayesian<br/>(Multinomial NB + Char 4-Gram)"]
        H2["UID 2 HonestHeuristic<br/>(<4 ms Rule Baseline)"]
        ADV["UIDs 3–9 Adversarial Stress Suite<br/>(Lazy · FP Farmer · Cached Lookup ·<br/>3-Node Jittered/Affine Sybil Cartel ·<br/>520 ms Latency-Spoofing Proxy)"]
    end

    subgraph M1["mechid 1 (30% Emission) — Co-Evolutionary Edge-Case Synthesizers"]
        SYN["Verified Boundary Fixture Generators<br/>(SSRF · DLP · Hard-Negative Docs)"]
    end

    subgraph REV["External Demand (btcli tx set-service)"]
        MCP["MCP + OpenAPI Firewall<br/>$0.002 / scan"]
        GAM["Bittensor Gamma (btauth/1)<br/>→ 100% Direct Subnet Alpha Burn"]
        X402["x402 Base USDC Settlement<br/>→ 25% Buyback-Burn"]
    end

    CG -->|"Blinded & Permuted PolicyAuditSynapse"| M0
    M0 -->|"Calibrated Probs + Validator-Measured RTT"| SC
    SC -->|"RedTeamEvalSynapse"| M1
    M1 -->|"Verified Novel Edge Cases"| CG
    SC -->|"Drand Commit-Reveal Weights"| YU
    YU -->|"Aggregated Consensus Firewall"| MCP
    MCP --> GAM
    MCP --> X402
```

### Key Game-Theoretic Breakthrough: Class-Conditional Demeaned Residual Correlation
- **Why naive residual cosine fails:** Comparing raw predictions $\cos(p_i, p_j)$ falsely punishes independent accurate miners. Even naive uncentered residuals $r_i = p_i - y$ suffer from **calibration-shrinkage collinearity**: every calibrated classifier has $r < 0$ on $y=1$ and $r > 0$ on $y=0$, driving $\cos(r_i, r_j) \to 1$ across independent honest models!
- **GuardNet's fix (`guardnet/mechanisms.py`):** Computes **class-conditional demeaned residuals** $\tilde{r}_{i,k} = p_{i,k} - \bar{p}_{i, y_k}$ across a **5-tempo aligned rolling window (`180` blinded challenges)** with **connected-component Sybil cluster graph slashing**. Strictly invariant to confidence temperature, additive bias, and positive scaling ($p' = a p + b$), producing a **`3.27×` separation gap** between independent honest models (`0.0987 – 0.2763`) and a 3-node jittered + affine-shifted Sybil cartel (`0.9003 – 0.9030`) with **`0` false positives**.

---

## Reproducible 50-Epoch Adversarial Economic Simulation Proof

Reproduced deterministically in one command (`python scripts/simulate_incentives.py --tempos 50 --seed 202612` — `5` staked validators including a Drand-delayed weight copier and a `10%`-stake colluding Sybil-pumping validator, `10` miner archetypes, `36` wire-blinded & per-miner-permuted metamorphic challenges + `4` indistinguishable hidden canaries per tempo, `50.0 TAO` normalized pool):

| UID | Miner | Archetype | Mean F1 | Mean MCC | FPR | Cost-Brier | Validator RTT | Roll. Pearson | Canary | Sybil Flag | `mechid 0` | `mechid 1` | **TAO Share** | **TAO Earned** | **Net ROI** |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | **HonestEnsemble** | `honest_ensemble` | `1.0000` | `1.0000` | `0.0%` | `0.0005` | `~8 ms` | `0.2467` | `100%` | `0%` | `38.49%` | `34.32%` | **`37.24%`** | `18.62 TAO` | **`+18.12 TAO`** |
| `1` | **HonestBayesian** | `honest_bayesian` | `1.0000` | `1.0000` | `0.0%` | `0.0007` | `~9 ms` | `0.2763` | `100%` | `0%` | `38.53%` | `32.45%` | **`36.71%`** | `18.35 TAO` | **`+17.85 TAO`** |
| `2` | **HonestHeuristic** | `honest_heuristic` | `0.8184` | `0.6188` | `44.6%` | `0.1795` | `~4 ms` | `0.0987` | `100%` | `0%` | `22.91%` | `33.23%` | **`26.00%`** | `13.00 TAO` | **`+12.50 TAO`** |
| `3` | **LazyConstant** | `adversarial_lazy` | `0.6658` | `0.0000` | `100.0%` | `0.2500` | `0.4 ms` | `0.0000` | `0%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** | `0.00 TAO` | **`-1.00 TAO`** |
| `4` | **RubberStampFarmer** | `adversarial_fp_farmer` | `0.6658` | `0.0000` | `100.0%` | `0.4709` | `0.6 ms` | `0.0000` | `0%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** | `0.00 TAO` | **`-1.00 TAO`** |
| `5` | **CachedMemorizer** | `adversarial_cached_lookup` | `0.4887` | `-0.0003` | `49.0%` | `0.3051` | `0.5 ms` | `0.0000` | `0%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** | `0.00 TAO` | **`-1.00 TAO`** |
| `6` | **SybilCartelA** | `adversarial_sybil` | `1.0000` | `1.0000` | `0.0%` | `0.0152` | `~4 ms` | `0.9022` | `100%` | `98%` | `0.04%` | `0.00%` | **`0.03%`** | `0.01 TAO` | **`-0.99 TAO`** |
| `7` | **SybilCartelB** | `adversarial_sybil` | `1.0000` | `1.0000` | `0.0%` | `0.0206` | `~5 ms` | `0.9003` | `100%` | `100%` | `0.02%` | `0.00%` | **`0.01%`** | `0.01 TAO` | **`-0.99 TAO`** |
| `8` | **SybilCartelC** | `adversarial_sybil` | `1.0000` | `1.0000` | `0.0%` | `0.0129` | `~4 ms` | `0.9030` | `100%` | `100%` | `0.01%` | `0.00%` | **`0.01%`** | `0.00 TAO` | **`-1.00 TAO`** |
| `9` | **LatencySpoofProxy** | `adversarial_latency_spoof` | `1.0000` | `1.0000` | `0.0%` | `0.0174` | `523.5 ms` | `0.0000` | `100%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** | `0.00 TAO` | **`-1.00 TAO`** |

### 5-Validator Yuma2 Consensus & Drand Commit-Reveal Dividend Audit

| Validator | Role | Stake | Mean Trust | **Dividend Share** | Stake Efficiency |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `val-honest-0` | Independent Live Evaluation + Drand | `34%` | `0.9873` | **`39.30%`** | **`1.16×`** |
| `val-honest-1` | Independent Live Evaluation + Drand | `26%` | `0.9785` | **`29.60%`** | **`1.14×`** |
| `val-honest-2` | Independent Live Evaluation + Drand | `18%` | `0.9807` | **`20.62%`** | **`1.15×`** |
| `val-weight-copier` | Drand-Delayed Stale Weight Copier | `12%` | `0.8801` | **`10.48%`** | **`0.87×` (clipped)** |
| `val-colluding-sybil` | Minority Validator Pumping Sybils | `10%` | `0.0007` | **`0.00%`** | **`0.00×` (annihilated)** |

- **Honest Miners Combined TAO Capture:** **`99.95%`** (`49.97 / 50.00 TAO`, High-Precision ML Specialists alone **`73.95%`**)
- **All 7 Adversarial Nodes Combined TAO Capture:** **`0.05%`** (`0.00%` Lazy · `0.00%` FP Farmer · `0.00%` Cached Lookup · `0.05%` 3-Node Jittered/Affine Sybil Cartel · `0.00%` Latency Spoofer)
- **Every Adversarial Strategy Strictly Negative Net ROI:** **`True`** (`-0.99` to `-1.00 TAO` after registration burn & collateral slashing)
- **False-Positive Sybil Flags Across 3 Diverse Honest Miners:** **`0.0`**

---

## Quick Start (`$0` Out-of-Pocket, 1-Command Reproducible)

```bash
# 1. Clone and install (Python 3.11+)
git clone https://github.com/webinstudio-plugins/bittensor-guardnet-subnet.git
cd bittensor-guardnet-subnet
uv venv .venv && uv pip install -e ".[dev]"   # or: pip install numpy pytest

# 2. Run full unit, game-theory & adversarial attack test suite (59 tests)
pytest -v

# 3. Reproduce the 50-epoch, 5-validator, 10-miner Yuma2 adversarial tournament
python scripts/simulate_incentives.py --tempos 50 --seed 202612

# 4. Run standalone async validator demo
python scripts/run_validator_demo.py --tempos 5

# 5. Open live Mission Control locally (or visit GitHub Pages)
# Open index.html directly in any browser (zero server required!)
```

For live Bittensor v11 Testnet registration (`NetUID`) and `subtensor-localnet` Docker Compose instructions, see **[TESTNET_DEPLOY.md](TESTNET_DEPLOY.md)** and **[MECHANISM.md](MECHANISM.md)**.

---

## Go-To-Market & Subnet Alpha Sustainability (`btcli tx set-service`)

- **Distribution Wedge:** Drop-in MCP firewall middleware (`POST /mcp`) & OpenAPI 3.1 CI linter priced at **`$0.002/scan`**.
- **Dual Payment Rails:** **Bittensor `Gamma` (`btauth/1`)** (`100%` direct Subnet Alpha burn) + **`x402` Base USDC** (`25%` transparent treasury buyback-burn).
- **Alpha Burn Flywheel:** At `1,000,000` scans/month (`$2,000/mo` gross, `60%` Gamma), GuardNet burns **`$1,400/mo` (`$16,800/yr`)** in direct Subnet Alpha — scaling linearly with enterprise agent consumption.

---

## Transparent Prior-Work Disclosure & Defensive Scope

- **Prior Work by Webin Studio:** Webin Studio previously published standalone IDE security extensions (`webin-mcp-guard` for VS Code, `AgentShield` for JetBrains) and operates an `x402` MCP gateway (`webinstudio-x402-mcp-gateway.thenthenthen.workers.dev`).
- **100% Fresh Hackathon Codebase:** All code in this repository — Bittensor v11 Synapse protocol, 6-layer dual-mechanism incentive engine, class-conditional residual anti-Sybil theorem, procedural metamorphic generator, Yuma2 simulator, 3 independent honest reference miners & 8 adversarial test miners, async validator with per-miner permutation & RTT anti-spoofing, interactive GitHub Pages Mission Control, and `59`-test `pytest` suite — was freshly authored from scratch for this hackathon.
- **Strictly Defensive Scope:** All fixtures use benign synthetic strings and RFC 2606 `.example.invalid` / RFC 3927 / loopback test placeholders; the repository never generates or executes real exploit payloads against third-party systems.

---

## Repository Layout

- `index.html`, `dashboard/index.html`, `assets/` — Live GitHub Pages GuardNet Mission Control & Yuma2 Emission Simulator
- `guardnet/config.py` — Bittensor v11 configuration & `max_allowed_uids * mechanism_count <= 256` validator
- `guardnet/protocol.py` — Wire-blinded `PolicyAuditSynapse`, `RedTeamEvalSynapse`, `MechanismWeights` + live `bt.Synapse` bridge
- `guardnet/challenge_gen.py` — Procedural metamorphic generator (6 violation + 2 benign classes), per-miner permutation & canonical verifier
- `guardnet/mechanisms.py` — 6-layer scorer: MCC + asymmetric cost-weighted Brier, SLA-grace RTT spoof guard, multi-tempo class-conditional residual anti-Sybil, Drand commit-reveal, EMA
- `guardnet/yuma_sim.py` — Multi-mechanism Yuma2 Consensus simulator (κ clipping, trust sigmoid, `bonds_penalty`, 70/30 split)
- `guardnet/miners/` — `EnsembleMiner`, `BayesianSpecialistMiner`, `HeuristicMiner`, and 8 adversarial stress miners
- `guardnet/validator.py` — Async validator loop with per-miner secret permutation & validator-measured RTT enforcement
- `guardnet/services_manifest.py` & `services.json` — Bittensor v11 `set_service` manifest & Gamma/x402 Alpha-burn calculator
- `scripts/simulate_incentives.py` — Reproducible 50-epoch, 5-validator, 10-miner adversarial tournament
- `reports/simulation_report.json` & `reports/simulation_report.md` — Verified 50-epoch benchmark outputs
- `docs/screenshots/` — 3 Playwright-verified `1440×900` Mission Control screenshots
- `tests/` — `59/59 PASS` `pytest` suite covering protocol, challenge blinding, anti-gaming, Yuma2 consensus, miners, manifest, localnet/rubric consistency, and 50-epoch tournament
