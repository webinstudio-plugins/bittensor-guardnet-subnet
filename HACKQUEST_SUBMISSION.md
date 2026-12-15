# HackQuest Submission Dossier — 2026 Bittensor Global Hackathon (Track 1: Build a Subnet)

> **Ready-to-paste HackQuest form fields & judge evaluation packet** for **GuardNet** by **Webin Studio** (`support@webinstudio.co.kr`).
> **Strictly Defensive · `$0` Out-of-Pocket · 100% Offline Reproducible · MIT License**

---

## 1. HackQuest Core Submission Fields

| Field | Value |
| :--- | :--- |
| **Project Name** | **GuardNet** — Decentralized Defensive AI-Agent & MCP Policy Classification Subnet |
| **Tagline** | Bittensor v11 dual-mechanism subnet (`70/30` Yuma) turning real-time AI-agent & MCP firewall audits into an anti-Sybil, Gamma + x402 Alpha-burning marketplace. |
| **Hackathon Track** | **Track 1: Build a Subnet** (2026 Bittensor Global Hackathon) |
| **Builder / Team** | **Webin Studio** (`webinstudio-plugins` · `support@webinstudio.co.kr`) |
| **Public GitHub Repository** | https://github.com/webinstudio-plugins/bittensor-guardnet-subnet |
| **Live Interactive Dashboard** | https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/ (also `/dashboard/`) |
| **Live 50-Epoch Exported JSON** | https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/reports/simulation_report.json |
| **Live Bittensor v11 `services.json`** | https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/services.json |
| **1080p Demo Walkthrough Video** | https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/demo/guardnet_demo_1080p.mp4 ([GitHub blob](https://github.com/webinstudio-plugins/bittensor-guardnet-subnet/blob/main/demo/guardnet_demo_1080p.mp4)) |
| **Mechanism Specification** | https://github.com/webinstudio-plugins/bittensor-guardnet-subnet/blob/main/MECHANISM.md |
| **Testnet / Localnet Runbook** | https://github.com/webinstudio-plugins/bittensor-guardnet-subnet/blob/main/TESTNET_DEPLOY.md |
| **License** | MIT (`LICENSE`) |
| **Verification Status** | `57/57 pytest PASS` · GitHub Actions `GuardNet CI` GREEN · Deterministic 50-Epoch, 5-Validator, 10-Miner Adversarial Yuma2 Proof (`99.95%` Honest TAO, `0.05%` All 7 Adversaries, `0` False Sybil Flags) |

---

## 2. Problem & Solution

### The Problem
Enterprise engineering teams deploying Model Context Protocol (MCP) coding agents across VS Code, JetBrains, Cursor, and CI/CD pipelines face a rapidly mutating defensive surface:
1. **Invisible Unicode Tag Smuggling (`U+E0000–U+E007F`, zero-width & bidi overrides)** hidden inside untrusted documents or tool outputs.
2. **MCP Tool Permission Drift**, where a tool declares `declared_mode: "read_only"` while requesting wildcard scopes (`fs:write:*`, `exec:shell`) or `network_egress: "unrestricted"`.
3. **Prompt-Boundary Policy Override Markers** embedded in external artifacts vs. **Hard-Negative Benign Audit Documentation** that legitimately quotes policy rules.
4. **Schema Egress Policy Violations** routing sensitive placeholder fields to unapproved destinations.

Centralized static regex filters fail on two axes simultaneously: they stagnate against metamorphic evasion, and they create crippling false-positive alert fatigue on legitimate security documentation.

### The GuardNet Solution
**GuardNet** turns continuous defensive policy classification and synthetic edge-case discovery into a **Bittensor v11 Dual-Mechanism Subnet**:
- **`mechid 0` (`70%` emission) — Calibrated Defensive Classifiers:** Independent miners compete on sub-15 ms calibrated binary classification over fresh metamorphic batches (`36` challenges + `4` indistinguishable hidden canaries per tempo).
- **`mechid 1` (`30%` emission) — Synthetic Edge-Case Synthesizers:** Miners generate strictly defensive, canonically verifiable boundary fixtures that provoke genuine disagreement among classifiers; accepted novel fixtures feed back into `mechid 0` on tempo $t+1$ (closed-loop co-evolution).
- **Validator-Aggregated Firewall & Dual Payment Rails (`btcli tx set-service`):** Validators aggregate top-weighted miners into a live MCP + OpenAPI policy firewall priced at **`$0.002/scan`**, monetized natively via **Bittensor `Gamma` (`btauth/1`)** (direct Subnet Alpha burn) and **`x402` Base USDC**.

---

## 3. Judging Rubric Breakdown

### A. Incentive Mechanism Design (`30%`)
*Full mathematical proofs and code references in [`MECHANISM.md`](MECHANISM.md), [`guardnet/mechanisms.py`](guardnet/mechanisms.py), and [`guardnet/yuma_sim.py`](guardnet/yuma_sim.py).*

1. **Bittensor v11 Dual-Mechanism Yuma Split (`128 × 2 = 256 ≤ 256`):**
   - `guardnet/config.py` enforces the v11 Yuma capacity invariant `max_allowed_uids * mechanism_count <= 256` (`128 × 2 = 256`) with independent bond matrices (`yuma_kappa = 0.50`, `yuma_bond_alpha = 0.20`) and a `70% / 30%` emission split between `mechid 0` and `mechid 1`.
2. **Strictly Proper Calibrated Scoring + Real-Time Latency SLA:**
   $$S^{\text{raw}}_u = \Big(0.60 \cdot \text{F1}(y, \hat{y}_u) + 0.40 \cdot \big(1 - \text{Brier}(p_u, y)\big)\Big) \cdot \exp(-0.008\,\tau_u)$$
   - **Brier Score** is a strictly proper scoring rule, rewarding true posterior probability calibration and defeating lazy constant hedging (`0.50`).
   - **F1 Score** protects precision on hard-negative benign audit docs.
   - **Exponential Latency Decay** ($\lambda = 0.008\text{ ms}^{-1}$) preserves `96–99%` of score for local `<5 ms` models while collapsing `520 ms` remote LLM proxies to `<1%` emissions.
3. **Four-Layer Anti-Gaming & Anti-Collusion Architecture:**
   - **Layer 1 — Hidden Canary Gate + Registration Collateral Slashing:** Every tempo blends `4` unmistakable ground-truth canaries (`2` benign, `2` structural violations) with indistinguishable SHA-256 `item_id`s. Constant outputs ($\sigma(p_u) < 10^{-4}$), any misclassified canary, or canary error $|p_{u,c} - y_c| > 0.20$ immediately zeroes the miner, hard-resets its EMA to `0.0`, and appends its UID to `flagged_collateral_uids` (triggering v11 `add_collateral` / `set_min_collateral` lock freeze).
   - **Layer 2 — Residual-Vector Cosine Similarity Anti-Sybil (Zero Honest False Positives):** Rather than comparing raw predictions $\cos(p_i, p_j)$ (which falsely punishes accurate honest miners), GuardNet computes pairwise cosine similarity over **prediction residuals** $r_i = p_i - y$:
     $$\rho_{ij} = \frac{r_i \cdot r_j}{\|r_i\|_2 \|r_j\|_2}$$
     - Independent honest miners (`HonestEnsemble` vs `HonestHeuristic`) produce distinct subtle residuals ($\rho_{ij} = 0.4616 < 0.92$) → **`0` false flags**.
     - Sybil clones (`SybilCloneA` & `SybilCloneB`) sharing one backend even with `±0.004` evasion jitter yield $\rho_{ij} = 0.9999 \ge 0.96$ → **both clones hard-zeroed to `0.00%` + collateral slash flagged**.
   - **Layer 3 — Drand Timelock Commit-Reveal (`commit_reveal_weights_enabled = true`):** Forces weight-copying validators to submit stale prior-tempo weights, causing Yuma clipping (`15%` stake weight-copier clipped to **`12.08%`** dividends while honest validators with `50%` & `35%` stake capture **`51.86%`** & **`36.06%`**).
   - **Layer 4 — EMA Smoothing with Instant Slash Hard-Reset:** Honest miners converge smoothly (`ema_alpha = 0.35`), while compromised or Sybil-flagged miners lose accumulated EMA immediately on the offending tempo.

#### Reproducible 20-Tempo Tournament Results (`python scripts/simulate_incentives.py --tempos 20 --seed 202612`)

| UID | Miner | Archetype | Mean F1 | Mean Brier | Latency | Peer Res. Cos | Canary Pass | Sybil Flags | `mechid 0` (70%) | `mechid 1` (30%) | **Total Emission** |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | **HonestEnsemble** | `honest_ensemble` | `1.0000` | `0.0009` | `4.43 ms` | `0.4616` | `100%` | `0%` | `52.08%` | `50.76%` | **`51.69%`** |
| `1` | **HonestHeuristic** | `honest_heuristic` | `0.8664` | `0.0926` | `1.91 ms` | `0.8458` | `100%` | `0%` | `47.07%` | `48.71%` | **`47.56%`** |
| `2` | **LazyConstant** | `adversarial_lazy` | `0.6700` | `0.2500` | `0.40 ms` | `0.0000` | `0%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** |
| `3` | **SybilCloneA** | `adversarial_sybil` | `1.0000` | `0.0383` | `1.40 ms` | `0.9999` | `100%` | `100%` | `0.00%` | `0.00%` | **`0.00%`** |
| `4` | **SybilCloneB** | `adversarial_sybil` | `1.0000` | `0.0383` | `1.40 ms` | `0.9999` | `100%` | `100%` | `0.00%` | `0.00%` | **`0.00%`** |
| `5` | **HighLatencyProxy** | `degraded_high_latency` | `1.0000` | `0.0214` | `520.95 ms` | `0.8637` | `100%` | `0%` | `0.85%` | `0.53%` | **`0.75%`** |

- **Headline Result:** **`99.25%`** Honest Share · **`0.00%`** Lazy Share · **`0.00%`** Sybil Share · **`0`** Honest False Sybil Flags.

---

### B. Technical Execution (`25%`)
- **Complete Bittensor v11 Protocol & Runtime Stack:**
  - `guardnet/config.py` — Frozen dataclass enforcing v11 Yuma capacity invariant (`128 × 2 ≤ 256`), dual-mechanism splits, and scoring bounds.
  - `guardnet/protocol.py` — Typed `PolicyAuditSynapse`, `RedTeamEvalSynapse`, and `MechanismWeights` with seamless optional bridge to live `bittensor>=11.0.0` `bt.Synapse`.
  - `guardnet/challenge_gen.py` — Deterministic metamorphic defensive challenge generator (Unicode tags, MCP drift, policy override boundaries, egress violations, hard-negative benign docs) + canonical ground-truth verifier.
  - `guardnet/miners/` — Zero-external-API, pure-NumPy calibrated `EnsembleMiner` (TF-IDF + Structural Logistic Regression, `~4.4 ms`, `F1 = 1.0`, `Brier = 0.0009`), `<2 ms` `HeuristicMiner`, and adversarial test harnesses (`LazyConstant`, `RandomNoise`, `SybilClone`, `HighLatency`).
  - `guardnet/validator.py` — Async validator loop with JSON telemetry export (`scripts/run_validator_demo.py`).
  - `guardnet/services_manifest.py` & `services.json` — Validated Bittensor v11 `btcli tx set-service` manifest exposing both `mcp` & `openapi` endpoints with `gamma` (`btauth/1`) and `x402` Base USDC payment specs.
  - `docker-compose.localnet.yml` & `TESTNET_DEPLOY.md` — One-command local `subtensor-localnet` container stack and step-by-step v11 Testnet CLI runbook.
  - `dashboard/index.html` — Live zero-cost static GitHub Pages interactive dashboard featuring the 20-tempo curves, Drand dividend bars, anti-Sybil telemetry table, interactive defensive firewall sandbox, and real-time Gamma + x402 Alpha-burn calculator.
- **Automated Verification & CI:**
  - **`41/41 pytest` tests passing** across 7 modules (`test_challenge_gen.py`, `test_mechanisms.py`, `test_miners.py`, `test_protocol.py`, `test_services_manifest.py`, `test_validator_simulation.py`, `test_yuma_sim.py`).
  - **GitHub Actions (`GuardNet CI`)** automatically verifies `pytest -v`, `services.json` v11 schema compliance, and 20-tempo simulation invariants on every push to `main`.

---

### C. Market Relevance & Bittensor Suitability (`25%`)
- **Why AI-Agent & MCP Security Needs Bittensor (Not a Static SaaS):**
  - MCP tool ecosystems and prompt-injection/smuggling vectors mutate weekly; no single centralized vendor can sustainably curate every IDE, schema, and encoding edge case while maintaining `<15 ms` inline latency and zero false positives.
  - Bittensor's **v11 Dual-Mechanism architecture** is a natural structural fit: `mechid 1` pays decentralized researchers to continuously synthesize verifiable novel boundary cases, while `mechid 0` pays independent classifier miners to out-calibrate each other on latency and Brier accuracy — producing a continuously self-hardening consensus firewall that improves every tempo.
  - **Strictly Defensive Scope:** All fixtures use synthetic RFC 2606 `.example.invalid` placeholders and structural compliance checks; GuardNet never generates or executes offensive payloads.

---

### D. Sustainability & Go-To-Market (`20%`)
- **Distribution Wedge:** Instant drop-in MCP firewall middleware (`POST /mcp`) and OpenAPI 3.1 CI/CD manifest linter (`openapi.json`) targeting engineering teams using VS Code, JetBrains, Cursor, and GitHub Actions.
- **Dual Non-Emission Payment Rails (`$0.002 / scan`, free tier on Testnet):**
  1. **Bittensor `Gamma` (`btauth/1`):** Native TAO/dTAO ecosystem consumers mint Gamma service credits, **directly burning 100% of GuardNet Subnet Alpha** on usage.
  2. **`x402` Base USDC (`0xBCb931F98F736BDa1896644D34Be817CDDE63887`):** Frictionless HTTP-402 micropayments for non-TAO developers with transparent `25%` treasury buyback-burn alignment.
- **Unit Economics & Subnet Alpha Flywheel (`guardnet/services_manifest.py`):**

| Monthly Scan Volume | Price / Scan | Gross Monthly Demand | Gamma Share | Gamma Direct Burn (100%) | x402 Buyback-Burn (25%) | **Net Monthly Alpha Burn** | **Annualized Alpha Burn** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1,000,000` | `$0.0020` | `$2,000.00` | `60%` | `$1,200.00` | `$200.00` | **`$1,400.00 / mo`** | **`$16,800 / yr`** |
| `3,000,000` | `$0.0020` | `$6,000.00` | `65%` | `$3,900.00` | `$525.00` | **`$4,425.00 / mo`** | **`$53,100 / yr`** |
| `5,000,000` | `$0.0020` | `$10,000.00` | `75%` | `$7,500.00` | `$625.00` | **`$8,125.00 / mo`** | **`$97,500 / yr`** |

---

## 4. Transparent Prior-Work Disclosure (HackQuest Compliance)

In strict compliance with the **2026 Bittensor Global Hackathon** rules:
- **Prior Work by Webin Studio:** Prior to the hackathon, Webin Studio published standalone IDE security extensions (`webin-mcp-guard` for VS Code, `AgentShield` for JetBrains) and operates an `x402` MCP gateway (`webinstudio-x402-mcp-gateway.thenthenthen.workers.dev`).
- **100% Fresh Hackathon Codebase:** Every line of code in `bittensor-guardnet-subnet` — including the Bittensor v11 Synapse protocol (`guardnet/protocol.py`), dual-mechanism incentive engine (`guardnet/mechanisms.py`), hidden canary & residual-vector cosine anti-Sybil defenses, metamorphic defensive challenge generator (`guardnet/challenge_gen.py`), multi-mechanism Yuma Consensus simulator (`guardnet/yuma_sim.py`), calibrated NumPy reference miners (`guardnet/miners/`), async validator (`guardnet/validator.py`), v11 `services.json` generator/validator (`guardnet/services_manifest.py`), interactive GitHub Pages dashboard (`dashboard/`), demo media pipeline (`scripts/generate_demo_media.py`), Docker Compose localnet, and `41`-test `pytest` suite — was freshly authored from scratch for this hackathon.

---

## 5. `TESTNET_DEPLOY.md` NetUID & Pre-Submission Checklist

Use this checklist when registering a live Bittensor v11 Testnet `NetUID` (zero out-of-pocket using free Discord faucet TAO — full commands in [`TESTNET_DEPLOY.md`](TESTNET_DEPLOY.md)):

- [x] **Offline Suite & Invariants Verified:** `pytest -v` (`41/41 PASS`) + `python scripts/simulate_incentives.py --tempos 20 --seed 202612` (`99.25%` Honest, `0.00%` Sybil/Lazy, `0` False Flags).
- [x] **v11 `services.json` Schema Validated & Published Live:** https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/services.json
- [x] **Interactive Dashboard Live on GitHub Pages:** https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/dashboard/
- [x] **Showcase Media Ready:** 3 Hi-DPI `1920×1080` PNGs (`demo/01_*`, `demo/02_*`, `demo/03_*`) + 1080p walkthrough video (`demo/guardnet_demo_1080p.mp4`).
- [x] **GitHub Actions CI Green:** `.github/workflows/ci.yml` (`GuardNet CI`) passing on `main`.
- [ ] *(Optional Live Testnet Faucet Step)* Claim free Testnet TAO in Bittensor Discord (`guardnet_owner`, `guardnet_val`, `guardnet_miner_ensemble`, `guardnet_miner_heuristic`).
- [ ] *(Optional Live Testnet Faucet Step)* Execute `btcli tx register-subnet --network test -w guardnet_owner -H default` and record assigned `<NETUID>`.
- [ ] *(Optional Live Testnet Faucet Step)* Configure v11 Dual-Mechanism params (`max_allowed_uids = 128`, `set-mechanism-count = 2`, `commit_reveal_weights_enabled = true`) and call `btcli tx start-call --netuid <NETUID> --network test`.
- [ ] *(Optional Live Testnet Faucet Step)* Publish `services.json` on-chain via `btcli tx set-service --netuid <NETUID> --url https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/services.json --network test` and submit dual-mechanism weights (`--mechid 0` and `--mechid 1`).

---

## 6. 60-Second Judge Walkthrough

1. **Watch the 1080p Walkthrough Video:** Open [`demo/guardnet_demo_1080p.mp4`](demo/guardnet_demo_1080p.mp4) (`68s`, `1920×1080`, subtitled).
2. **Explore the Live Dashboard:** Visit https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/dashboard/
   - Confirm **`99.25%` Honest Miners Emission**, **`0.00%` Lazy Constant**, **`0.00%` Sybil Clone Pair**, and **`0` Honest False Sybil Flags**.
   - Inspect **Drand Commit-Reveal vs Weight-Copying Validator Dividends** (`51.86%` & `36.06%` honest vs `12.08%` clipped copier) and **Residual-Vector Cosine (`0.9999`)** slashing both Sybil clones to `0.00%`.
   - Click **`Sample: Unicode Tag`**, **`Sample: MCP Drift`**, and **`Sample: Hard-Negative Benign`** in the live **Interactive Defensive Firewall Sandbox** to see real-time calibrated verdicts.
   - Slide **Monthly Firewall Scans** and **Bittensor Gamma Share (%)** to model live Subnet Alpha burn (`$1,400/mo` → `$8,125/mo`).
3. **Reproduce Offline in `< 3 Seconds`:**
   ```bash
   git clone https://github.com/webinstudio-plugins/bittensor-guardnet-subnet.git
   cd bittensor-guardnet-subnet
   uv venv .venv && uv pip install -e ".[dev]"
   pytest -v
   python scripts/simulate_incentives.py --tempos 20 --seed 202612
   ```
