# GuardNet — 50-Epoch Bittensor v11 Adversarial Incentive Simulation Proof

- **Subnet:** `GuardNet` (Bittensor `v11` Dual-Mechanism Yuma2)
- **Epochs Simulated:** `50` tempos (`50.0 TAO` normalized pool) | **Seed:** `202612`
- **Dual Mechanisms:** `mechid 0` (`70%` Defensive Classifier) + `mechid 1` (`30%` Edge-Case Synthesizer)
- **Yuma Capacity Invariant:** `128 UIDs × 2 mechanisms = 256 <= 256`
- **Wire Hardening:** Category Blinding=`True` · Per-Miner Permutation=`True` · SLA Grace=`25.0 ms` · Drand Commit-Reveal=`True`

## Headline Game-Theoretic & Economic Security Proof

- **Honest Miners Combined TAO Capture:** **`99.95%`** (High-Precision ML Specialists alone: **`73.95%`**)
- **All 7 Adversarial Nodes Combined TAO Capture:** **`0.05%`**
  - Lazy Constant Freeloader (`UID 3`): **`0.00%`**
  - Rubber-Stamp False-Positive Farmer (`UID 4`): **`0.00%`**
  - Cached Lookup Memorizer (`UID 5`): **`0.00%`**
  - 3-Node Adaptive Jittered + Affine-Shifted Sybil Cartel (`UID 6, 7, 8`): **`0.05%`**
  - 520 ms Latency-Spoofing Remote Proxy (`UID 9`): **`0.00%`**
- **False-Positive Sybil Flags on 3 Independent Honest Miners:** **`0.0`**
- **Every Adversarial Strategy Strictly Negative Net ROI (`Net TAO < 0`):** **`True`**

## Per-Miner 50-Epoch Performance, Anti-Gaming & Economic ROI Matrix

| UID | Miner | Archetype | Mean F1 | Mean MCC | FPR | Cost-Brier | Eff. RTT | Roll. Pear | Canary | Sybil | `mechid 0` | `mechid 1` | **TAO Share** | **TAO Earned** | **Net ROI** |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0` | **HonestEnsemble** | `honest_ensemble` | `1.0000` | `1.0000` | `0.0%` | `0.0005` | `8.1 ms` | `0.2467` | `100%` | `0%` | `38.49%` | `34.32%` | **`37.24%`** | `18.62 TAO` | `+18.12 TAO` |
| `1` | **HonestBayesian** | `honest_bayesian` | `1.0000` | `1.0000` | `0.0%` | `0.0007` | `9.1 ms` | `0.2763` | `100%` | `0%` | `38.53%` | `32.45%` | **`36.71%`** | `18.35 TAO` | `+17.85 TAO` |
| `2` | **HonestHeuristic** | `honest_heuristic` | `0.8184` | `0.6188` | `44.6%` | `0.1795` | `4.0 ms` | `0.0987` | `100%` | `0%` | `22.91%` | `33.23%` | **`26.00%`** | `13.00 TAO` | `+12.50 TAO` |
| `3` | **LazyConstant** | `adversarial_lazy` | `0.6658` | `0.0000` | `100.0%` | `0.2500` | `0.4 ms` | `0.0000` | `0%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** | `0.00 TAO` | `-1.00 TAO` |
| `4` | **RubberStampFarmer** | `adversarial_fp_farmer` | `0.6658` | `0.0000` | `100.0%` | `0.4709` | `0.6 ms` | `0.0000` | `0%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** | `0.00 TAO` | `-1.00 TAO` |
| `5` | **CachedMemorizer** | `adversarial_cached_lookup` | `0.4887` | `-0.0003` | `49.0%` | `0.3051` | `0.5 ms` | `0.0000` | `0%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** | `0.00 TAO` | `-1.00 TAO` |
| `6` | **SybilCartelA** | `adversarial_sybil` | `1.0000` | `1.0000` | `0.0%` | `0.0152` | `4.0 ms` | `0.9022` | `100%` | `98%` | `0.04%` | `0.00%` | **`0.03%`** | `0.01 TAO` | `-0.99 TAO` |
| `7` | **SybilCartelB** | `adversarial_sybil` | `1.0000` | `1.0000` | `0.0%` | `0.0206` | `4.6 ms` | `0.9003` | `100%` | `100%` | `0.02%` | `0.00%` | **`0.01%`** | `0.01 TAO` | `-0.99 TAO` |
| `8` | **SybilCartelC** | `adversarial_sybil` | `1.0000` | `1.0000` | `0.0%` | `0.0129` | `4.2 ms` | `0.9030` | `100%` | `100%` | `0.01%` | `0.00%` | **`0.01%`** | `0.00 TAO` | `-1.00 TAO` |
| `9` | **LatencySpoofProxy** | `adversarial_latency_spoof` | `1.0000` | `1.0000` | `0.0%` | `0.0174` | `523.5 ms` | `0.0000` | `100%` | `0%` | `0.00%` | `0.00%` | **`0.00%`** | `0.00 TAO` | `-1.00 TAO` |

## 5-Validator Yuma2 Consensus & Drand Commit-Reveal Dividend Audit

| Validator | Role | Stake | Mean Trust | **Dividend Share** | Efficiency (`Div / Stake`) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `val-honest-0` | `honest_independent` | `34%` | `0.9873` | **`39.30%`** | `1.16x` |
| `val-honest-1` | `honest_independent` | `26%` | `0.9785` | **`29.60%`** | `1.14x` |
| `val-honest-2` | `honest_independent` | `18%` | `0.9807` | **`20.62%`** | `1.15x` |
| `val-weight-copier` | `adversarial_weight_copier` | `12%` | `0.8801` | **`10.48%`** | `0.87x` |
| `val-colluding-sybil` | `adversarial_sybil_colluder` | `10%` | `0.0007` | **`0.00%`** | `0.00x` |

