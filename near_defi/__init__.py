"""Typed Python helpers for NEAR DeFi analytics."""

from .analytics import apy_from_rewards, impermanent_loss, rank_pools_by_apy, sum_portfolio_usd, yocto_to_near
from .models import Balance, PoolSnapshot, PortfolioPosition
from .rpc import JsonRpcError, NearRpcClient

__all__ = [
    "Balance",
    "JsonRpcError",
    "NearRpcClient",
    "PoolSnapshot",
    "PortfolioPosition",
    "apy_from_rewards",
    "impermanent_loss",
    "rank_pools_by_apy",
    "sum_portfolio_usd",
    "yocto_to_near",
]

__version__ = "0.1.0"
