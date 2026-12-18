# GuardNet — Bittensor v11 Testnet & Localnet Deployment Runbook

> **Out-of-Pocket Budget:** Strictly `$0` (uses free Bittensor Testnet faucet TAO or local `subtensor-localnet` devnet accounts).
> **Entity / Receiver:** Webin Studio (`Base USDC`: `0xBCb931F98F736BDa1896644D34Be817CDDE63887`).

---

## 1. Install Bittensor v11 SDK & `btcli` (`uv`)

```bash
uv venv .venv
source .venv/bin/activate   # Windows PowerShell: .venv\Scripts\Activate.ps1
uv pip install -e ".[bittensor,dev]"
btcli --version
```

---

## 2. Create Wallets & Claim Free Testnet TAO (`$0`)

```bash
# Subnet owner coldkey + default hotkey
btcli wallet create -w guardnet_owner -H default

# Independent Validator & 3 Honest Reference Miners
btcli wallet create -w guardnet_val -H default
btcli wallet create -w guardnet_miner_ensemble -H default
btcli wallet create -w guardnet_miner_bayesian -H default
btcli wallet create -w guardnet_miner_heuristic -H default
```

1. Join the official Bittensor Discord:
   https://discord.gg/qasY3HA9F9
   Request free Testnet TAO for your `guardnet_owner`, `guardnet_val`, and miner coldkeys.
2. Verify balance:
   ```bash
   btcli wallet balance --network test -w guardnet_owner
   ```

---

## 3. Register GuardNet Subnet on Bittensor v11 Testnet

```bash
# 3.1 Preview registration cost (dry-run)
btcli tx register-subnet --dry-run --network test -w guardnet_owner -H default

# 3.2 Register new subnet and record assigned <NETUID>
btcli tx register-subnet --network test -w guardnet_owner -H default
```

### 3.3 Configure Bittensor v11 Dual-Mechanism Hyperparameters (`mechid 0` + `mechid 1`)
Bittensor v11 Yuma Consensus enforces the invariant:
$$\text{max\_allowed\_uids} \times \text{mechanism\_count} \le 256$$

Before raising `mechanism_count` to `2`, set `max_allowed_uids` to `128` (`128 × 2 = 256`):

```bash
# Set max_allowed_uids = 128 first, then enable 2 mechanisms
btcli sudo set --netuid <NETUID> --param max_allowed_uids --value 128 --network test -w guardnet_owner
btcli tx set-mechanism-count --netuid <NETUID> --count 2 --network test -w guardnet_owner

# Verify dual-mechanism configuration and emission split (70% mechid 0 / 30% mechid 1)
btcli query mechanism-count --netuid <NETUID> --network test
btcli query mechanism-emission-split --netuid <NETUID> --network test

# Enable Drand Timelock Commit-Reveal to block validator weight-copying
btcli sudo set --netuid <NETUID> --param commit_reveal_weights_enabled --value true --network test -w guardnet_owner
```

### 3.4 Activate Subnet Trading & Epoch Emissions (`start-call`)

```bash
btcli tx start-call --netuid <NETUID> --network test -w guardnet_owner
```

---

## 4. Register Validator & Reference Miners + Optional v11 Collateral

```bash
# Register Validator + 3 Honest Reference Miners via burned-register
btcli tx burned-register --netuid <NETUID> --network test -w guardnet_val -H default
btcli tx burned-register --netuid <NETUID> --network test -w guardnet_miner_ensemble -H default
btcli tx burned-register --netuid <NETUID> --network test -w guardnet_miner_bayesian -H default
btcli tx burned-register --netuid <NETUID> --network test -w guardnet_miner_heuristic -H default

# (Optional Bittensor v11 Collateral Floor for Sybil/Canary slashing readiness)
btcli tx add-collateral --netuid <NETUID> --amount 5 --network test -w guardnet_miner_ensemble -H default
btcli tx set-min-collateral --netuid <NETUID> --amount 5 --network test -w guardnet_miner_ensemble -H default
```

---

## 5. Publish On-Chain `services.json` (`btcli tx set-service`)

Publish GuardNet's native Bittensor v11 `services.json` manifest exposing **MCP** + **OpenAPI** endpoints with **Gamma (`btauth/1`)** + **x402 Base USDC** payment rails:

```bash
btcli tx set-service \
  --netuid <NETUID> \
  --url https://webinstudio-plugins.github.io/bittensor-guardnet-subnet/services.json \
  --network test \
  -w guardnet_owner -H default
```

Verify the published manifest locally before submitting:
```bash
python -c "import json; from guardnet.services_manifest import validate_services_manifest; print(validate_services_manifest(json.load(open('services.json'))))"
```

---

## 6. Submit Dual-Mechanism Weights (`mechid 0` & `mechid 1`)

When `commit_reveal_weights_enabled=true`, Bittensor v11 automatically Drand-timelock encrypts `set-weights` submissions and auto-decrypts them on-chain at the target reveal round:

```bash
# Mechanism 0 (70% emission): Calibrated Defensive Policy Classifier (UIDs 0=Ensemble, 1=Bayesian, 2=Heuristic)
btcli tx set-weights --netuid <NETUID> --mechid 0 \
  --uids 0,1,2 --weights 0.3852,0.3856,0.2292 \
  --network test -w guardnet_val -H default

# Mechanism 1 (30% emission): Synthetic Defensive Edge-Case Generator
btcli tx set-weights --netuid <NETUID> --mechid 1 \
  --uids 0,1,2 --weights 0.3432,0.3245,0.3323 \
  --network test -w guardnet_val -H default
```

---

## 7. Zero-Token Local Reproducibility (`subtensor-localnet` Docker Compose)

Run the full local chain + GuardNet 50-epoch adversarial simulation & `pytest` verification with zero faucet wait time:

```bash
docker compose -f docker-compose.localnet.yml up --abort-on-container-exit
```

Or run completely offline in pure Python (`< 15 seconds`):

```bash
uv run pytest -v
uv run python scripts/simulate_incentives.py --tempos 50 --seed 202612
uv run python scripts/run_validator_demo.py --tempos 5
```
