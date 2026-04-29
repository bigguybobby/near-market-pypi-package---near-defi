from __future__ import annotations

from decimal import Decimal
from math import sqrt

from .models import PoolSnapshot, PortfolioPosition

YOCTO = Decimal(10) ** 24


def yocto_to_near(value: int | str) -> Decimal:
    return Decimal(int(value)) / YOCTO


def sum_portfolio_usd(positions: list[PortfolioPosition] | tuple[PortfolioPosition, ...]) -> Decimal:
    return sum((position.value_usd for position in positions), Decimal("0"))


def apy_from_rewards(reward_usd_per_day: float, principal_usd: float) -> float:
    if principal_usd <= 0:
        return 0.0
    return (reward_usd_per_day * 365 / principal_usd) * 100


def impermanent_loss(price_ratio: float) -> float:
    """Return constant-product LP impermanent loss as a negative percent.

    `price_ratio` is new_price / old_price. A value of 4 means the asset moved
    4x versus the paired asset.
    """
    if price_ratio <= 0:
        raise ValueError("price_ratio must be positive")
    retained = 2 * sqrt(price_ratio) / (1 + price_ratio)
    return (retained - 1) * 100


def rank_pools_by_apy(pools: list[PoolSnapshot] | tuple[PoolSnapshot, ...]) -> list[PoolSnapshot]:
    return sorted(pools, key=lambda pool: pool.estimated_fee_apy, reverse=True)


def normalize_route(route: list[str] | tuple[str, ...]) -> tuple[str, ...]:
    if len(route) < 2:
        raise ValueError("a route needs at least two tokens")
    return tuple(token.strip().lower() for token in route)
