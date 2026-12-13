# GuardNet — 20-Tempo Bittensor v11 Dual-Mechanism Incentive Simulation Report

- **Subnet:** `GuardNet` (Bittensor `v11`)
- **Tempos Simulated:** `20` | **Seed:** `202612`
- **Dual Mechanisms:** `mechid 0` (`70%` Defensive Classifier) + `mechid 1` (`30%` Edge-Case Synthesizer)
- **Yuma Capacity Invariant:** `128 UIDs × 2 mechanisms = 256 <= 256`

## Headline Anti-Gaming & Emission Separation Proof

- **Honest Miners Combined Emission Share:** **`99.25%`** (Target: `> 90%`)
- **Lazy Constant Miner Emission Share:** **`0.00%`** (Caught by Hidden Canary Gate + Collateral Slashing Flag)
- **Sybil Clone Pair Combined Emission Share:** **`0.00%`** (Caught by Residual-Vector Cosine Similarity + Proposal Jaccard Gate)
- **High-Latency Proxy Emission Share:** **`0.75%`** (Suppressed by `exp(-0.008 * latency_ms)`)
- **False-Positive Sybil Flags on Honest Miners:** **`0.0`**

## Per-Miner 20-Tempo Performance & Emission Breakdown

| UID | Miner | Archetype | Mean F1 | Mean Brier | Mean Latency | Max Peer Res. Cos | Canary Pass | Sybil Flags | `mechid 0` (70%) | `mechid 1` (30%) | **Total Emission** |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | **HonestEnsemble** | `honest_ensemble` | `1.0000` | `0.0009` | `4.43 ms` | `0.4616` | `100%` | `0%` | `52.08%` | `50.76%` | **`51.69%`** |
| `1` | **HonestHeuristic** | `honest_heuristic` | `0.8664` | `0.0926` | `1.91 ms` | `0.8458` | `100%` | `0%` | `47.07%` | `48.71%` | **`47.56%`** |
| `2` | **LazyConstant** | `adversarial_lazy` | `0.6700` | `0.2500` | `0.40 ms` | `0.0000` | `0%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** |
| `3` | **SybilCloneA** | `adversarial_sybil` | `1.0000` | `0.0383` | `1.40 ms` | `0.9999` | `100%` | `100%` | `0.00%` | `0.00%` | **`0.00%`** |
| `4` | **SybilCloneB** | `adversarial_sybil` | `1.0000` | `0.0383` | `1.40 ms` | `0.9999` | `100%` | `100%` | `0.00%` | `0.00%` | **`0.00%`** |
| `5` | **HighLatencyProxy** | `degraded_high_latency` | `1.0000` | `0.0214` | `520.95 ms` | `0.8637` | `100%` | `0%` | `0.85%` | `0.53%` | **`0.75%`** |

## Multi-Validator Yuma Consensus & Drand Commit-Reveal Dividends

- `val-honest-0` (`50%` stake, independent live evaluation): **`51.86%`** dividend share
- `val-honest-1` (`35%` stake, independent live evaluation): **`36.06%`** dividend share
- `val-weight-copier` (`15%` stake, stale Drand-delayed copy): **`12.08%`** dividend share (clipped below stake share by Yuma consensus alignment!)

