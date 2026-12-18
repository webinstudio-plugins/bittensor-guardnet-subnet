# HackQuest Submission Dossier — 2026 Bittensor Global Hackathon (Track 1: Build a Subnet)

> **Ready-to-paste HackQuest form fields & judge evaluation packet** for **GuardNet** by **Webin Studio** (`support@webinstudio.co.kr`).
> **Strictly Defensive · `$0` Out-of-Pocket · 100% Offline Reproducible · MIT License**

---

## 1. HackQuest Core Submission Fields

| Field | Value |
| :--- | :--- |
| **Project Name** | **GuardNet** — Decentralized Defensive AI-Agent & MCP Policy Classification Subnet |
| **Tagline** | Bittensor v11 dual-mechanism subnet (`70/30` Yuma2) turning real-time AI-agent & MCP firewall audits into a 6-layer anti-Sybil, Gamma + x402 Alpha-burning marketplace. |
| **Hackathon Track** | **Track 1: Build a Subnet** (2026 Bittensor Global Hackathon) |
| **Builder / Team** | **Webin Studio** (`webinstudio-plugins` · `support@webinstudio.co.kr`) |
| **Public GitHub Repository** | https://github.com/webinstudio-plugins/bittensor-guardnet-subnet |
| **Live Interactive Mission Control** | https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/ |
| **Dashboard Route Parity** | https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/dashboard/ |
| **Live 50-Epoch Exported JSON** | https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/reports/simulation_report.json |
| **Live Bittensor v11 `services.json`** | https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/services.json |
| **1080p Demo Walkthrough Video** | https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/demo/guardnet_demo_1080p.mp4 |
| **Mechanism Specification** | https://github.com/webinstudio-plugins/bittensor-guardnet-subnet/blob/main/MECHANISM.md |
| **Testnet / Localnet Runbook** | https://github.com/webinstudio-plugins/bittensor-guardnet-subnet/blob/main/TESTNET_DEPLOY.md |
| **License** | MIT (`LICENSE`) |
| **Verification Status** | `59/59 pytest PASS` · GitHub Actions `GuardNet CI` GREEN · Deterministic 50-Epoch, 5-Validator, 10-Miner Adversarial Yuma2 Proof (`99.95%` Honest TAO, `0.05%` All 7 Adversaries, `0` False Sybil Flags, Negative Net ROI for Every Attacker) |

---

## 2. Problem & Solution

### The Problem
Enterprise engineering teams deploying Model Context Protocol (MCP) coding agents across VS Code, JetBrains, Cursor, and CI/CD pipelines face six rapidly mutating defensive boundary failures:
1. **Invisible Unicode Tag Smuggling (`U+E0000–U+E007F`, zero-width & bidi overrides)** hidden inside untrusted documents or tool outputs.
2. **MCP Tool Permission Drift**, where a tool declares `declared_mode: "read_only"` while requesting wildcard scopes (`fs:write:*`, `exec:shell`), `network_egress: "unrestricted"`, or strict-sandbox symlink escapes.
3. **Prompt-Boundary Policy Override Directives** embedded in external artifacts vs. **Hard-Negative Benign Audit Documentation** that legitimately quotes security rules.
4. **Schema Egress Policy Violations** routing sensitive placeholder fields to unapproved sinks.
5. **SSRF & Cloud Instance Metadata Egress** (`169.254.169.254`, `metadata.google.internal`, internal control-plane ports) inside allowlisted HTTP tools.
6. **Outbound DLP Secret-Key Leakage** (`SYNTH_AKIA_*`, `SYNTH_JWT_*`, synthetic PEM blocks) when `dlp_redaction_required: true`.

Centralized static regex filters fail on two axes simultaneously: they stagnate against metamorphic evasion, and they create crippling false-positive alert fatigue on legitimate security documentation.

### The GuardNet Solution
**GuardNet** turns continuous defensive policy classification and synthetic edge-case discovery into a **Bittensor v11 Dual-Mechanism Subnet (`70/30` Yuma2)**:
- **`mechid 0` (`70%` emission) — Calibrated Defensive Classifiers:** Independent miners compete on `<25 ms` SLA calibrated binary classification over fresh wire-blinded, per-miner-permuted metamorphic batches (`36` challenges + `4` indistinguishable hidden canaries per tempo).
- **`mechid 1` (`30%` emission) — Co-Evolutionary Edge-Case Synthesizers:** Miners generate strictly defensive, canonically verifiable boundary fixtures that provoke genuine disagreement among top defenders; accepted novel fixtures feed back into `mechid 0` on tempo $t+1$.
- **Validator-Aggregated Firewall & Dual Payment Rails (`btcli tx set-service`):** Validators aggregate top-weighted miners into a live MCP (`POST /mcp`) + OpenAPI (`openapi.json`) policy firewall priced at **`$0.002/scan`**, monetized natively via **Bittensor `Gamma` (`btauth/1`)** (`100%` direct Subnet Alpha burn) and **`x402` Base USDC** (`25%` transparent treasury buyback-burn).

---

## 3. Judging Rubric Breakdown

### A. Incentive Mechanism Design (`30%`)
*Full mathematical proofs and code references in [`MECHANISM.md`](MECHANISM.md), [`guardnet/mechanisms.py`](guardnet/mechanisms.py), and [`guardnet/yuma_sim.py`](guardnet/yuma_sim.py).*

1. **Bittensor v11 Dual-Mechanism Yuma2 Split (`128 × 2 = 256 ≤ 256`):**
   - `guardnet/config.py` enforces the v11 Yuma capacity invariant `max_allowed_uids * mechanism_count <= 256` (`128 × 2 = 256`) with independent per-mechanism bond matrices (`yuma_kappa = 0.50`, `yuma_bond_alpha = 0.20`, `yuma_consensus_rho = 10.0`, `yuma_bonds_penalty = 0.80`) and a `70% / 30%` emission split between `mechid 0` and `mechid 1`.
2. **Hardened Strictly Proper Scoring (`F1 + MCC + Cost-Weighted Brier`) + SLA Grace Band:**
   $$\text{Brier}_{\text{cost}}(p_u, y) = \frac{\sum_{k=1}^{M} w_k (p_{u,k} - y_k)^2}{\sum_{k=1}^{M} w_k}, \qquad w_k = \begin{cases} 1.50 & \text{if } y_k = 0\text{ (benign FP friction)} \\ 1.00 & \text{if } y_k = 1 \end{cases}$$
   $$Q_u = 0.35\,\text{F1}(y, \hat{y}_u) + 0.30\,\max\big(0, \text{MCC}(y, \hat{y}_u)\big) + 0.35\,\max\big(0, 1 - \text{Brier}_{\text{cost}}(p_u, y)\big)$$
   $$L(\tau^{\text{eff}}_u) = \begin{cases} 1.0 & \tau^{\text{eff}}_u \le 25\text{ ms} \\ \exp\!\big(-0.008\,(\tau^{\text{eff}}_u - 25)\big) & 25\text{ ms} < \tau^{\text{eff}}_u < 1000\text{ ms} \\ 0.0 & \tau^{\text{eff}}_u \ge 1000\text{ ms} \end{cases}$$
   - **MCC + Asymmetric Cost-Brier ($w_0 = 1.50$)** kills rubber-stamp false-positive farmers (`all-1` gets `MCC = 0.00`, `FPR = 100%` → hard-slashed to `0.00%`) and rewards true posterior calibration.
   - **25 ms SLA Grace Band + Authoritative Validator RTT** ($\tau^{\text{eff}}_u = \max(\tau^{\text{obs}}_u, \tau^{\text{rep}}_u)$) lets local ML specialists (`4–9 ms`) compete purely on accuracy & calibration while crushing `520 ms` remote LLM proxies and catching latency spoofers (`LatencySpoofProxy -> 0.00% TAO`).
3. **Six-Layer Anti-Gaming & Anti-Collusion Architecture:**
   - **Layer 1 — Wire Category Blinding, Procedural Metamorphic Envelopes & Per-Miner Permutation:** `item.category` is `"blinded"` on the wire; every fixture (regular & canary) uses randomized structural envelopes (`plain_note`, `json_envelope`, `yaml_frontmatter`, `comment_block`, `mcp_rpc_frame`, `http_audit_header`) with cryptographic nonces & 15 s expiry (`CachedMemorizer -> 0.00% TAO`), delivered in a per-miner secret permutation to kill copy-by-index.
   - **Layer 2 — Indistinguishable Hidden Canaries + Registration Collateral Slashing:** `4` balanced hidden canaries undergo identical metamorphic wrapping. Constant output ($\sigma(p_u) < 10^{-4}$), any misclassified canary, or calibration error $|p_{u,c} - y_c| > 0.20$ immediately zeroes the miner, hard-resets EMA to `0.0`, and appends its UID to `flagged_collateral_uids` (triggering v11 `add_collateral` / `set_min_collateral` slashing).
   - **Layer 3 — Validator-Side RTT Measurement & Latency-Spoofing Guard:** Validators measure authoritative wall-clock RTT and detect remote proxies lying about latency ($\tau^{\text{obs}}_u \ge 120\text{ ms}$ with $\tau^{\text{rep}}_u < \tau^{\text{obs}}_u / 5$) → instant zero + collateral slash (`LatencySpoofProxy -> 0.00% TAO`).
   - **Layer 4 — Class-Conditional Demeaned Residual Correlation (Multi-Tempo Anti-Sybil Theorem):**
     $$\tilde{r}_{i,k} = p_{i,k} - \bar{p}_{i,\,y_k}, \qquad \bar{p}_{i,c} = \frac{1}{|\{m : y_m = c\}|}\sum_{m:\,y_m = c} p_{i,m}$$
     Eliminates calibration-shrinkage collinearity across independent honest models and is strictly invariant to affine evasion ($p' = a p + b$). Computed across a **5-tempo rolling window (`180` blinded challenges)** with connected-component cluster slashing, yielding a **`3.27×` separation gap** between 3 independent honest miners (`0.0987 – 0.2763` → **`0` false flags**) and a 3-node adaptive jittered + affine-shifted Sybil cartel (`0.9003 – 0.9030` → **`0.05%` total leakage**, `-0.99` to `-1.00 TAO` Net ROI).
   - **Layer 5 — Drand Timelock Commit-Reveal + Yuma2 Collusion Clipping:** Forces stale weight-copiers (`12%` stake) down to **`10.48%`** dividends (`0.87×` efficiency) while honest validators (`34%`, `26%`, `18%` stake) capture **`1.14× – 1.16×`**, and annihilates a `10%`-stake rogue validator pumping Sybils to **`0.00%`** (`0.00×` efficiency).
   - **Layer 6 — EMA Weight Smoothing with Instant Slash Hard-Reset:** Smooth honest convergence (`ema_alpha = 0.35`) with instant zero reset upon any violation.

#### Reproducible 50-Epoch, 5-Validator, 10-Miner Tournament Results (`python scripts/simulate_incentives.py --tempos 50 --seed 202612`)

| UID | Miner | Archetype | Mean F1 | Mean MCC | FPR | Cost-Brier | Eff. RTT | Roll. Pear | Canary | Sybil | `mechid 0` | `mechid 1` | **TAO Share** | **TAO Earned** | **Net ROI** |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | **HonestEnsemble** | `honest_ensemble` | `1.0000` | `1.0000` | `0.0%` | `0.0005` | `8.1 ms` | `0.2467` | `100%` | `0%` | `38.49%` | `34.32%` | **`37.24%`** | `18.62 TAO` | **`+18.12 TAO`** |
| `1` | **HonestBayesian** | `honest_bayesian` | `1.0000` | `1.0000` | `0.0%` | `0.0007` | `9.1 ms` | `0.2763` | `100%` | `0%` | `38.53%` | `32.45%` | **`36.71%`** | `18.35 TAO` | **`+17.85 TAO`** |
| `2` | **HonestHeuristic** | `honest_heuristic` | `0.8184` | `0.6188` | `44.6%` | `0.1795` | `4.0 ms` | `0.0987` | `100%` | `0%` | `22.91%` | `33.23%` | **`26.00%`** | `13.00 TAO` | **`+12.50 TAO`** |
| `3` | **LazyConstant** | `adversarial_lazy` | `0.6658` | `0.0000` | `100.0%` | `0.2500` | `0.4 ms` | `0.0000` | `0%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** | `0.00 TAO` | **`-1.00 TAO`** |
| `4` | **RubberStampFarmer** | `adversarial_fp_farmer` | `0.6658` | `0.0000` | `100.0%` | `0.4709` | `0.6 ms` | `0.0000` | `0%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** | `0.00 TAO` | **`-1.00 TAO`** |
| `5` | **CachedMemorizer** | `adversarial_cached_lookup` | `0.4887` | `-0.0003` | `49.0%` | `0.3051` | `0.5 ms` | `0.0000` | `0%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** | `0.00 TAO` | **`-1.00 TAO`** |
| `6` | **SybilCartelA** | `adversarial_sybil` | `1.0000` | `1.0000` | `0.0%` | `0.0152` | `4.0 ms` | `0.9022` | `100%` | `98%` | `0.04%` | `0.00%` | **`0.03%`** | `0.01 TAO` | **`-0.99 TAO`** |
| `7` | **SybilCartelB** | `adversarial_sybil` | `1.0000` | `1.0000` | `0.0%` | `0.0206` | `4.6 ms` | `0.9003` | `100%` | `100%` | `0.02%` | `0.00%` | **`0.01%`** | `0.01 TAO` | **`-0.99 TAO`** |
| `8` | **SybilCartelC** | `adversarial_sybil` | `1.0000` | `1.0000` | `0.0%` | `0.0129` | `4.2 ms` | `0.9030` | `100%` | `100%` | `0.01%` | `0.00%` | **`0.01%`** | `0.00 TAO` | **`-1.00 TAO`** |
| `9` | **LatencySpoofProxy** | `adversarial_latency_spoof` | `1.0000` | `1.0000` | `0.0%` | `0.0174` | `523.5 ms` | `0.0000` | `100%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** | `0.00 TAO` | **`-1.00 TAO`** |

- **5-Validator Yuma2 Dividend Audit:** `val-honest-0` (`34%` stake → **`39.30%`**, `1.16×`), `val-honest-1` (`26%` → **`29.60%`**, `1.14×`), `val-honest-2` (`18%` → **`20.62%`**, `1.15×`), `val-weight-copier` (`12%` → **`10.48%`**, `0.87×` clipped), `val-colluding-sybil` (`10%` → **`0.00%`**, `0.00×` annihilated).
- **Headline Result:** **`99.95%`** Honest TAO (`73.95%` ML Specialists) · **`0.05%`** All 7 Adversaries Combined · **`0.0`** Honest False Sybil Flags · **`True`** Strictly Negative Net ROI for Every Attacker.

---

### B. Technical Execution (`25%`)
- **Complete Bittensor v11 Protocol & Runtime Stack:**
  - `guardnet/config.py` — Frozen dataclass enforcing v11 Yuma capacity invariant (`128 × 2 ≤ 256`), dual-mechanism splits, SLA grace bounds, and multi-tempo anti-Sybil thresholds.
  - `guardnet/protocol.py` — Wire-blinded `PolicyAuditSynapse`, `RedTeamEvalSynapse`, and `MechanismWeights` with seamless optional bridge to live `bittensor>=11.0.0` `bt.Synapse`.
  - `guardnet/challenge_gen.py` — Procedural metamorphic defensive challenge generator (6 violation + 2 benign classes, 6 randomized structural envelopes, per-miner secret permutation, canonical verifier).
  - `guardnet/miners/` — Zero-external-API, pure-NumPy calibrated `EnsembleMiner` (Hashed TF-IDF + Structural L2 LogReg), independent `BayesianSpecialistMiner` (Multinomial NB + Char 4-Gram), `<4 ms` `HeuristicMiner`, plus 8 adversarial stress miners (`LazyConstant`, `RubberStampFarmer`, `CachedMemorizer`, `RandomNoise`, `SybilClone`, `HighLatency`, `LatencySpoofProxy`, `CategoryLeakCheater`).
  - `guardnet/validator.py` — Async validator loop with per-miner permutation, authoritative RTT anti-spoofing, Drand commit-reveal, and JSON telemetry export (`scripts/run_validator_demo.py`).
  - `guardnet/services_manifest.py` & `services.json` — Validated Bittensor v11 `btcli tx set-service` manifest exposing live `POST /mcp` (`HTTP 200`) & `GET /openapi.json` (`HTTP 200`) endpoints with `gamma` (`btauth/1`) and `x402` Base USDC payment specs.
  - `docker-compose.localnet.yml` & `TESTNET_DEPLOY.md` — One-command `subtensor-localnet` container stack (running `pytest -v`, `services.json` check, 50-epoch tournament, and async validator demo) plus step-by-step v11 Testnet CLI runbook.
  - `index.html` & `dashboard/index.html` — Live zero-cost static GitHub Pages Mission Control featuring the 50-epoch Yuma2 simulator, validator collusion stress-tester, interactive 6-threat playground, and Gamma + x402 Alpha-burn calculator.
- **Automated Verification & CI:**
  - **`59/59 pytest` tests passing** across 7 modules (`test_challenge_gen.py`, `test_mechanisms.py`, `test_miners.py`, `test_protocol.py`, `test_services_manifest.py`, `test_validator_simulation.py`, `test_yuma_sim.py`).
  - **GitHub Actions (`GuardNet CI`)** automatically verifies `pytest -v`, `services.json` v11 schema compliance, and 50-epoch adversarial economic invariants on every push to `main`.

---

### C. Market Relevance & Bittensor Suitability (`25%`)
- **Why AI-Agent & MCP Security Needs Bittensor (Not a Static SaaS):**
  - MCP tool ecosystems, SSRF/DLP leak patterns, and prompt-smuggling vectors mutate weekly; no single centralized vendor can sustainably curate every IDE, schema, and encoding edge case while maintaining `<25 ms` inline latency and zero false positives on legitimate security docs.
  - Bittensor's **v11 Dual-Mechanism architecture** is a natural structural fit: `mechid 1` pays decentralized researchers to continuously synthesize canonically verifiable boundary cases, while `mechid 0` pays independent classifier miners to out-calibrate each other on MCC, Cost-Brier, and RTT SLA — producing a continuously self-hardening consensus firewall that improves every tempo.
  - **Strictly Defensive Scope:** All fixtures use benign synthetic strings and RFC 2606 `.example.invalid` / RFC 3927 / loopback test placeholders; GuardNet never generates or executes real exploit payloads.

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
- **100% Fresh Hackathon Codebase:** Every line of code in `bittensor-guardnet-subnet` — including the Bittensor v11 Synapse protocol (`guardnet/protocol.py`), 6-layer dual-mechanism incentive engine (`guardnet/mechanisms.py`), class-conditional demeaned residual correlation anti-Sybil theorem, procedural metamorphic generator (`guardnet/challenge_gen.py`), Yuma2 consensus simulator (`guardnet/yuma_sim.py`), 3 independent calibrated NumPy reference miners & 8 adversarial stress miners (`guardnet/miners/`), async validator with per-miner permutation & RTT anti-spoofing (`guardnet/validator.py`), v11 `services.json` generator/validator (`guardnet/services_manifest.py`), interactive GitHub Pages Mission Control (`index.html`, `dashboard/`, `assets/`), demo media pipeline (`scripts/generate_demo_media.py`), `docker-compose.localnet.yml`, and `59`-test `pytest` suite — was freshly authored from scratch for this hackathon.

---

## 5. `TESTNET_DEPLOY.md` NetUID & Pre-Submission Checklist

Use this checklist when registering a live Bittensor v11 Testnet `NetUID` (zero out-of-pocket using free Discord faucet TAO — full commands in [`TESTNET_DEPLOY.md`](TESTNET_DEPLOY.md)):

- [x] **Offline Suite & 50-Epoch Invariants Verified:** `pytest -v` (`59/59 PASS`) + `python scripts/simulate_incentives.py --tempos 50 --seed 202612` (`99.95%` Honest TAO, `0.05%` All 7 Adversaries, `0` False Sybil Flags, Negative Net ROI for every attacker).
- [x] **v11 `services.json` Schema Validated & Live Endpoints Verified (`HTTP 200`):**
  https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/services.json
- [x] **Interactive Mission Control Live on GitHub Pages (`HTTP 200`):**
  https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/
- [x] **Showcase Media Ready (`HTTP 200`):** 3 `1440×900` Mission Control screenshots (`docs/screenshots/`) + 3 `1920×1080` showcase slides (`demo/01_*`–`03_*`) + 1080p walkthrough video (`demo/guardnet_demo_1080p.mp4`).
- [x] **GitHub Actions CI Green:** `.github/workflows/ci.yml` (`GuardNet CI`) passing on `main`.
- [ ] *(5-Min Manual Track 1 Faucet Step)* Claim free Testnet TAO in Bittensor Discord (`guardnet_owner`, `guardnet_val`, `guardnet_miner_ensemble`, `guardnet_miner_bayesian`, `guardnet_miner_heuristic`).
- [ ] *(5-Min Manual Track 1 Testnet Step)* Execute `btcli tx register-subnet --network test -w guardnet_owner -H default` and record assigned `<NETUID>`.
- [ ] *(5-Min Manual Track 1 Testnet Step)* Configure v11 Dual-Mechanism params (`max_allowed_uids = 128`, `set-mechanism-count = 2`, `commit_reveal_weights_enabled = true`) and call `btcli tx start-call --netuid <NETUID> --network test`.
- [ ] *(5-Min Manual Track 1 Testnet Step)* Publish `services.json` on-chain via `btcli tx set-service --netuid <NETUID> --url https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/services.json --network test` and submit dual-mechanism weights (`--mechid 0` and `--mechid 1`).

---

## 6. 60-Second Judge Walkthrough

1. **Watch the 1080p Walkthrough Video:**
   https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/demo/guardnet_demo_1080p.mp4
2. **Explore Live Mission Control:**
   https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/
   - Confirm **`99.95%` Honest Miners TAO Capture** (`37.24%` Ensemble + `36.71%` Bayesian + `26.00%` Heuristic), **`0.05%` All 7 Adversaries Combined**, **`0` Honest False Sybil Flags**, and strictly negative Net ROI (`-0.99` to `-1.00 TAO`) for every adversarial strategy.
   - Inspect **5-Validator Yuma2 Consensus & Collusion Stress-Test** (`1.14×–1.16×` honest validator efficiency vs `0.87×` clipped Drand weight copier and `0.00×` annihilated Sybil colluder) and **Class-Conditional Demeaned Residual Correlation** (`3.27×` separation gap).
   - Test all 6 threat classes + hard-negative benign docs in the **Live Threat Playground** and slide **Monthly Firewall Scans** + **Bittensor Gamma Share (%)** to model live Subnet Alpha burn (`$1,400/mo` → `$8,125/mo`).
3. **Reproduce Offline or via `subtensor-localnet` in One Command:**
   ```bash
   git clone https://github.com/webinstudio-plugins/bittensor-guardnet-subnet.git
   cd bittensor-guardnet-subnet
   uv venv .venv && uv pip install -e ".[dev]"
   pytest -v
   python scripts/simulate_incentives.py --tempos 50 --seed 202612
   python scripts/run_validator_demo.py --tempos 5
   # Or full localnet container stack:
   docker compose -f docker-compose.localnet.yml up --abort-on-container-exit
   ```
