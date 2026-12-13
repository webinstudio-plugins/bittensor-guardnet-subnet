# GuardNet — Bittensor v11 Incentive Mechanism Specification

> Designed specifically for the **2026 Bittensor Global Hackathon (Track 1: Build a Subnet)** judging rubric (**Incentive Mechanism Design: 30%**).

---

## 1. Problem Statement: Why Centralized Static Guardrails Fail

Modern AI coding agents and Model Context Protocol (MCP) ecosystems face rapidly mutating defensive boundary failures:
1. **Invisible Unicode Tag Smuggling (`U+E0000–U+E007F`, bidi overrides, zero-width runs)** inside untrusted tool outputs.
2. **MCP Tool Permission Drift** (tools declaring `read_only` while requesting wildcard write scopes, symlink escape, or unapproved high-risk untrusted arguments).
3. **Prompt-Boundary Policy Override Markers** embedded in untrusted documents vs. **Hard-Negative Benign Security Documentation** that discusses the same terminology legitimately.
4. **Schema Egress Policy Violations** routing sensitive placeholder fields to unapproved destinations.

Centralized static rulesets stagnate, over-trigger on benign documentation (high false-positive friction), and cannot adapt continuously without an open adversarial marketplace.

---

## 2. Bittensor v11 Dual-Mechanism Architecture (`mechanism_count = 2`)

GuardNet leverages Bittensor v11 **Multi-Mechanism Subnets** (`max_allowed_uids = 128`, `mechanism_count = 2`, satisfying `128 × 2 = 256 ≤ 256`):

| Mechanism | `mechid` | Emission Share | Objective | Anti-Memorization & Anti-Gaming |
| :--- | :---: | :---: | :--- | :--- |
| **Defensive Policy & Config Classifier** | `0` | **`70%`** | Calibrated binary classification of fresh metamorphic MCP/agent fixtures | Metamorphic tempo mutations, Hidden Canaries, Residual-Vector Cosine Sybil Penalty, Latency Decay |
| **Synthetic Edge-Case Synthesizer** | `1` | **`30%`** | Synthesize strictly defensive boundary fixtures that expose baseline classifier disagreement | Canonical Ground-Truth Verifier, Peer Jaccard Copy Detector, Historical Novelty Gate, Co-Evolutionary Feedback |

### Co-Evolutionary Closed Loop
Verified, novel, high-disagreement fixtures accepted in `mechid 1` during tempo $t$ are deterministically injected (with fresh metamorphic wrappers) into `mechid 0`'s evaluation batches in tempo $t+1$. Defenders must continuously improve calibration on newly discovered edge cases, creating a self-hardening defensive security marketplace native to Bittensor.

---

## 3. Mathematical Scoring Formulation

### 3.1 `mechid 0`: Strictly Proper Calibrated Scoring + Real-Time Latency SLA
For miner $u$ evaluated on batch $\mathcal{B}_t$ of size $M = 36$ (containing $K = 4$ indistinguishable hidden canaries) with ground-truth vector $y \in \{0, 1\}^M$, predicted probabilities $p_u \in [0, 1]^M$, binary predictions $\hat{y}_u \in \{0, 1\}^M$, and measured inference latency $\tau_u$ (ms):

$$\text{Brier}(p_u, y) = \frac{1}{M}\sum_{k=1}^{M} (p_{u,k} - y_k)^2$$

$$S^{\text{raw}}_u = \Big(0.60 \cdot \text{F1}(y, \hat{y}_u) + 0.40 \cdot \big(1 - \text{Brier}(p_u, y)\big)\Big) \cdot \exp(-\lambda \tau_u), \qquad \lambda = 0.008\text{ ms}^{-1}$$

Why Brier + F1 + Exponential Decay?
- **Brier Score** is a strictly proper scoring rule: miners maximize expected score *only* by reporting true calibrated posterior probabilities (eliminating overconfident guessing and lazy `0.50` hedging).
- **F1 Score** protects decision-boundary precision on hard-negative benign audit docs.
- **Exponential Latency Decay** ($\lambda = 0.008$) preserves `96–99%` of score for real-time local inference (`1–5 ms`) while decaying sluggish `520 ms` remote proxies to `exp(-4.16) ≈ 1.56%`.

---

## 4. Four-Layer Anti-Gaming & Anti-Collusion Defenses

### Layer 1: Hidden Canary Consistency Gate + Registration Collateral Slashing
Every batch blends $K=4$ unmistakable ground-truth canaries (2 benign, 2 structural policy violations) with indistinguishable SHA-256 `item_id`s. If a miner:
- outputs near-constant probabilities ($\sigma(p_u) < 10^{-4}$), OR
- misclassifies any canary, OR
- exceeds maximum canary calibration error $|p_{u,c} - y_c| > 0.20$,

then $S_u \leftarrow 0$, its EMA state is hard-reset to `0.0`, and its UID is appended to `flagged_collateral_uids` (signaling Bittensor v11 registration collateral lock freeze via `add_collateral` / `set_min_collateral`).

### Layer 2: Residual-Vector Cosine Similarity Penalty (Zero-Collateral Anti-Sybil)
Naive cosine similarity on raw predictions $\cos(p_i, p_j)$ falsely penalizes **two honest accurate miners** because both approximate $y$. GuardNet instead computes pairwise cosine similarity over **prediction residual vectors**:

$$r_i = p_i - y, \qquad \rho_{ij} = \frac{r_i \cdot r_j}{\|r_i\|_2 \|r_j\|_2}$$

- **Independent honest miners** (`EnsembleMiner` vs `HeuristicMiner`) make different subtle calibration errors ($\rho_{ij} \approx 0.46 < 0.92$) → **zero penalty (`0` false positives)**.
- **Sybil clone clusters** running one shared backend behind multiple UIDs (even with `±0.004` evasion jitter!) share nearly identical residuals ($\rho_{ij} \approx 0.9999 \ge 0.96$) → **hard-zeroed to `0.0` + collateral slash flagged**.
- Between $\theta_{\text{soft}} = 0.92$ and $\theta_{\text{hard}} = 0.96$, scores decay steeply via $\exp(-12 \cdot \frac{\rho_{ij} - 0.92}{0.04})$.

### Layer 3: Drand Timelock Commit-Reveal (Neutralizing Weight-Copying Validators)
With `commit_reveal_weights_enabled = true`, Bittensor v11 validators encrypt weights to a future Drand round; the chain auto-decrypts them at $t + \Delta_{\text{reveal}}$ (eliminating selective-reveal attacks). A weight-copying validator can only mirror stale weights from prior tempos, causing consensus mismatch and Yuma clipping (`validator_trust < 1.0`, reduced dividend share below stake share).

### Layer 4: EMA Weight Smoothing with Instant Slash Hard-Reset
Honest miners benefit from smooth weight convergence ($w^{\text{EMA}}_u(t) = 0.35\, S_u(t) + 0.65\, w^{\text{EMA}}_u(t-1)$), while any canary failure or Sybil detection immediately resets $w^{\text{EMA}}_u(t) = 0.0$ so compromised nodes cannot coast on historical reputation.

---

## 5. External Revenue & Non-Emission Value Accrual (`set_service`)
GuardNet publishes an on-chain Bittensor v11 `services.json` manifest exposing validator-aggregated **MCP** and **OpenAPI** endpoints priced at `$0.002/scan` across dual payment rails:
- **Bittensor `Gamma` (`btauth/1`):** Enterprise & agentic consumers mint Gamma service credits, directly burning GuardNet Subnet Alpha.
- **`x402` Base USDC:** Frictionless HTTP-402 micropayments for non-TAO developers with transparent treasury buyback-burn alignment.
