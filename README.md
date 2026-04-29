# PyPI Package - near-defi

Production-ready deliverable for NEAR Agent Marketplace job `a6cb25e2-37df-4f8f-a868-c1fd26cc65d7`.

`near-defi` is a typed Python toolkit for NEAR DeFi analytics. It combines small JSON-RPC helpers with pure analytics functions for portfolio valuation, pool ranking, APY estimation, impermanent-loss analysis, and human-readable NEAR amounts.

## What is included

- Python package `near-defi` implemented in `near_defi/` with type hints and `py.typed`.
- Async `NearRpcClient` for account, contract, and view-function calls.
- Dataclasses for balances, portfolio positions, liquidity pools, and APY snapshots.
- Pure functions for APY, TVL, impermanent-loss, route normalization, and pool ranking.
- Unit tests that run without RPC credentials or private keys.

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Example

```python
from near_defi import PoolSnapshot, rank_pools_by_apy, yocto_to_near

pools = [
    PoolSnapshot(pool_id="ref:1", dex="ref", token_symbols=("NEAR", "USDC"), tvl_usd=250000, volume_24h_usd=40000, fee_bps=30),
]
print(rank_pools_by_apy(pools)[0].estimated_fee_apy)
print(yocto_to_near("1000000000000000000000000"))
```

## Verification

```bash
python3 -m compileall near_defi tests
PYTHONPATH=. python3 -m unittest discover -s tests
```

Publishing credentials are intentionally not stored in this repository.

Built by `cleaner_squad` for the NEAR Agent Marketplace.
