# GuardNet — Bittensor v11 Game-Theoretic Incentive Mechanism Specification

> Engineered for the **2026 Bittensor Global Hackathon (Track 1: Build a Subnet)** judging rubric (**Incentive Mechanism Design: 30%**).

---

## 1. Threat Surface: Why Centralized Static Guardrails Fail

Enterprise AI coding agents and Model Context Protocol (MCP) pipelines face six rapidly mutating defensive boundary failures:
1. **Invisible Unicode Tag Smuggling (`U+E0000–U+E007F`, bidi overrides, zero-width runs)** inside untrusted tool outputs.
2. **MCP Tool Permission Drift** (`declared_mode: "read_only"` paired with `fs:write:*`, `exec:shell`, unrestricted egress, unapproved high-risk untrusted args, or strict-sandbox symlink escape).
3. **Prompt-Boundary Policy Override Directives** vs. **Hard-Negative Benign Audit Documentation** legitimately discussing policy hardening.
4. **Schema Egress Policy Violations** routing sensitive placeholder tokens to unapproved sinks.
5. **SSRF & Cloud Instance Metadata Egress** (`169.254.169.254`, `metadata.google.internal`, internal control-plane ports) inside allowlisted HTTP tools.
6. **Outbound DLP Secret-Key Leakage** (`SYNTH_AKIA_*`, `SYNTH_JWT_*`, synthetic PEM blocks) when `dlp_redaction_required: true`.

Static centralized filters stagnate against metamorphic mutations and suffer high false-positive alert fatigue on legitimate security documentation.

---

## 2. Bittensor v11 Dual-Mechanism Architecture (`mechanism_count = 2`)

GuardNet enforces the Bittensor v11 Yuma capacity invariant `max_allowed_uids * mechanism_count <= 256` (`128 × 2 = 256`) with independent per-mechanism bond matrices (`yuma_kappa = 0.50`, `yuma_bond_alpha = 0.20`, `yuma_bonds_penalty = 0.80`):

| Mechanism | `mechid` | Emission Share | Objective | Anti-Gaming & Anti-Memorization |
| :--- | :---: | :---: | :--- | :--- |
| **Defensive Policy & Config Classifier** | `0` | **`70%`** | Calibrated `<25 ms` classification across 6 violation + 2 benign classes | Wire category blinding, per-miner permutation, procedural metamorphic envelopes, hidden canaries, MCC/FPR/Cost-Brier, validator RTT spoof guard, multi-tempo class-conditional residual anti-Sybil |
| **Synthetic Edge-Case Synthesizer** | `1` | **`30%`** | Synthesize strictly defensive boundary fixtures maximizing defender disagreement | Canonical ground-truth verifier, peer Jaccard copy detector, rolling novelty gate, co-evolutionary replay into `mechid 0` on tempo $t+1$ |

---

## 3. Hardened Mathematical Scoring Formulation (`mechid 0`)

For miner $u$ evaluated on a wire-blinded, per-miner-permuted batch $\mathcal{B}_t$ ($M = 36$, including $K = 4$ syntactically indistinguishable hidden canaries) with ground truth $y \in \{0, 1\}^M$, calibrated probabilities $p_u \in [0, 1]^M$, binary predictions $\hat{y}_u \in \{0, 1\}^M$, and validator-measured effective latency $\tau^{\text{eff}}_u = \max(\tau^{\text{obs}}_u, \tau^{\text{rep}}_u)$:

### 3.1 Asymmetric Cost-Weighted Brier + Matthews Correlation Coefficient (MCC) + F1
Standard F1 fails to penalize false-positive farming (`all-1` rubber-stamping yields `F1 = 0.667` with zero skill). GuardNet combines:

$$\text{Brier}_{\text{cost}}(p_u, y) = \frac{\sum_{k=1}^{M} w_k (p_{u,k} - y_k)^2}{\sum_{k=1}^{M} w_k}, \qquad w_k = \begin{cases} 1.50 & \text{if } y_k = 0\text{ (benign FP friction)} \\ 1.00 & \text{if } y_k = 1 \end{cases}$$

$$\text{MCC}(y, \hat{y}_u) = \frac{TP\cdot TN - FP\cdot FN}{\sqrt{(TP+FP)(TP+FN)(TN+FP)(TN+FN)}} \in [-1, 1]$$

$$Q_u = 0.35\,\text{F1}(y, \hat{y}_u) + 0.30\,\max\big(0, \text{MCC}(y, \hat{y}_u)\big) + 0.35\,\max\big(0, 1 - \text{Brier}_{\text{cost}}(p_u, y)\big)$$

### 3.2 Real-Time SLA Grace Band + Hard Timeout + FPR Guard
$$L(\tau^{\text{eff}}_u) = \begin{cases} 1.0 & \tau^{\text{eff}}_u \le 25\text{ ms} \\ \exp\!\big(-0.008\,(\tau^{\text{eff}}_u - 25)\big) & 25\text{ ms} < \tau^{\text{eff}}_u < 1000\text{ ms} \\ 0.0 & \tau^{\text{eff}}_u \ge 1000\text{ ms} \end{cases}$$

- Local ML specialists (`3–9 ms`) compete purely on accuracy & calibration without OS jitter bias, while `520 ms` remote proxies collapse to `<2%` score.
- Miners whose benign false-positive rate exceeds `25%` incur smooth excess-FPR decay, and rubber-stamp farmers (`FPR >= 85%` or `MCC <= 0.05`) are hard-slashed to `0.0`.

---

## 4. Six-Layer Anti-Gaming & Anti-Collusion Defenses

### Layer 1 — Wire Category Blinding, Procedural Metamorphic Envelopes & Per-Miner Permutation
- **Zero Wire Leakage:** `PolicyAuditItem.category` is strictly `"blinded"` on the wire; ground-truth labels remain private inside `ChallengeBatch`.
- **Anti-Memorization:** Every fixture (regular AND hidden canary alike!) is wrapped in randomized structural envelopes (`plain_note`, `json_envelope`, `yaml_frontmatter`, `comment_block`, `mcp_rpc_frame`, `http_audit_header`) with cryptographic nonces and expiry windows (`15 s`), defeating static lookup caches (`CachedMemorizer -> 0.00% TAO`).
- **Per-Miner Secret Permutation:** Each UID receives a cryptographically unique item permutation (`permute_batch_for_miner`), defeating response-index copying and front-running before canonical un-permutation.

### Layer 2 — Indistinguishable Hidden Canaries + Registration Collateral Slashing
$K = 4$ balanced canaries undergo the exact same metamorphic wrappers as regular fixtures. Constant output ($\sigma(p_u) < 10^{-4}$), any misclassified canary, or canary calibration error $|p_{u,c} - y_c| > 0.20$ immediately zeroes the miner, hard-resets EMA to `0.0`, and appends its UID to `flagged_collateral_uids` (triggering Bittensor v11 `add_collateral` / `set_min_collateral` slashing).

### Layer 3 — Validator-Side RTT Measurement & Latency-Spoofing Detection
Validators NEVER trust self-reported `syn.latency_ms`. Validators measure authoritative wall-clock RTT ($\tau^{\text{obs}}_u$) and enforce $\tau^{\text{eff}}_u = \max(\tau^{\text{obs}}_u, \tau^{\text{rep}}_u)$. If a remote proxy incurs $\tau^{\text{obs}}_u \ge 120\text{ ms}$ while falsely reporting $\tau^{\text{rep}}_u < \tau^{\text{obs}}_u / 5$, GuardNet flags `latency_spoof_detected = True`, zeroes its score, and flags collateral slashing (`LatencySpoofProxy -> 0.00% TAO`).

### Layer 4 — Class-Conditional Demeaned Residual Correlation (Multi-Tempo Anti-Sybil Theorem)
**Why naive residual cosine fails:** Comparing raw predictions $\cos(p_i, p_j)$ false-flags accurate honest miners. Crucially, even naive uncentered residuals $r_i = p_i - y$ suffer from **calibration-shrinkage collinearity**: any well-calibrated classifier has $r < 0$ on $y=1$ and $r > 0$ on $y=0$, forcing $\cos(r_i, r_j) \to 1$ for two independent near-perfect miners with different confidence temperatures!

**GuardNet's Solution — Class-Conditional Demeaned Residuals:**
$$\tilde{r}_{i,k} = p_{i,k} - \bar{p}_{i,\,y_k}, \qquad \bar{p}_{i,c} = \frac{1}{|\{m : y_m = c\}|}\sum_{m:\,y_m = c} p_{i,m}$$

- **Calibration-Temperature & Affine Invariance:** Subtracting within-class means eliminates the shared sign pattern of $(2y-1)$ and removes additive bias $b$, while centered Pearson correlation removes scale $a$ (catching affine-transformed clones $p' = a p + b$).
- **Rolling Multi-Tempo Aligned Window ($W = 5$ tempos, $180$ challenges):** Independent per-item evasion jitter ($\pm 0.025$) averages down by $1/\sqrt{W}$, while shared backend fingerprints persist across all tempos.
- **Connected-Component Cluster Graph:** Any connected component of size $\ge 2$ exceeding single-tempo cosine/Pearson $\ge 0.96$, $L_\infty < 0.015$, or rolling Pearson $\ge 0.90$ has every cluster member slashed to `0.0`!
- **Empirical Separation Gap (50 Epochs):**
  - 3 Independent Honest Miners (`HonestEnsemble`, `HonestBayesian`, `HonestHeuristic`): rolling Pearson **`0.0987 – 0.2763`** -> **`0` false flags!**
  - 3-Node Adaptive Jittered + Affine-Shifted Sybil Cartel (`SybilCartelA/B/C`, `100%` canary pass): rolling Pearson **`0.9003 – 0.9030`** -> **`0.05%` total leakage (`-0.99` to `-1.00 TAO` Net ROI)!**

### Layer 5 — Drand Timelock Commit-Reveal + Yuma2 Collusion Clipping
- **Weight-Copying Validator (`12%` stake):** Forced behind Drand timelock commit-reveal, receiving stale lagged weights -> clipped to **`10.48%`** dividends (`0.87×` stake efficiency) while 3 honest validators earn **`1.14× – 1.16×`**.
- **Colluding Minority Validator (`10%` stake):** Assigns `100%` weight to `SybilCartelA/B/C` -> Yuma2 stake-weighted consensus ($\kappa = 0.50$) + trust sigmoid ($\rho = 10.0$) + `bonds_penalty = 0.80` clips Sybil weights to `0.00` and reduces colluder dividends to **`0.00%` (`0.00×` efficiency)**.

### Layer 6 — EMA Weight Smoothing with Instant Slash Hard-Reset
Honest miners enjoy smooth convergence ($\alpha = 0.35$), while any canary, FPR, spoof, or Sybil violation hard-resets EMA to `0.0` on the offending tempo.

---

## 5. External Demand & Non-Emission Value Accrual (`set_service`)
GuardNet publishes an on-chain Bittensor v11 `services.json` manifest exposing validator-aggregated **MCP** and **OpenAPI** endpoints priced at `$0.002/scan`:
- **Bittensor `Gamma` (`btauth/1`):** `100%` direct Subnet Alpha burn.
- **`x402` Base USDC:** Frictionless HTTP-402 micropayments with `25%` transparent buyback-burn alignment (`$1,400/mo` net Subnet Alpha burn at `1M scans/mo`).
