from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True, slots=True)
class Balance:
    token: str
    raw_amount: int
    decimals: int = 24

    @property
    def amount(self) -> Decimal:
        return Decimal(self.raw_amount) / (Decimal(10) ** self.decimals)


@dataclass(frozen=True, slots=True)
class PortfolioPosition:
    token: str
    amount: Decimal
    price_usd: Decimal
    protocol: str | None = None

    @property
    def value_usd(self) -> Decimal:
        return self.amount * self.price_usd


@dataclass(frozen=True, slots=True)
class PoolSnapshot:
    pool_id: str
    dex: str
    token_symbols: tuple[str, ...]
    tvl_usd: float
    volume_24h_usd: float
    fee_bps: int = 30

    @property
    def fees_24h_usd(self) -> float:
        return self.volume_24h_usd * self.fee_bps / 10_000

    @property
    def estimated_fee_apy(self) -> float:
        if self.tvl_usd <= 0:
            return 0.0
        return (self.fees_24h_usd * 365 / self.tvl_usd) * 100
