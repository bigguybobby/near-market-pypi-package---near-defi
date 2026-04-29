from decimal import Decimal

from near_defi import PortfolioPosition, sum_portfolio_usd

positions = [
    PortfolioPosition("NEAR", Decimal("12.5"), Decimal("3.20"), protocol="wallet"),
    PortfolioPosition("USDC", Decimal("100"), Decimal("1"), protocol="ref"),
]

print("portfolio_usd", sum_portfolio_usd(positions))
