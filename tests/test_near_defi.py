from decimal import Decimal
import unittest

from near_defi import PoolSnapshot, PortfolioPosition, apy_from_rewards, impermanent_loss, rank_pools_by_apy, sum_portfolio_usd, yocto_to_near


class NearDefiTests(unittest.TestCase):
    def test_yocto_to_near(self):
        self.assertEqual(yocto_to_near("1000000000000000000000000"), Decimal("1"))

    def test_portfolio_value(self):
        positions = [
            PortfolioPosition("NEAR", Decimal("10"), Decimal("3.5")),
            PortfolioPosition("USDC", Decimal("5"), Decimal("1")),
        ]
        self.assertEqual(sum_portfolio_usd(positions), Decimal("40.0"))

    def test_apy_and_pool_ranking(self):
        self.assertAlmostEqual(apy_from_rewards(10, 1000), 365.0)
        slow = PoolSnapshot("1", "ref", ("A", "B"), tvl_usd=100_000, volume_24h_usd=1_000)
        fast = PoolSnapshot("2", "ref", ("N", "U"), tvl_usd=100_000, volume_24h_usd=10_000)
        self.assertEqual(rank_pools_by_apy([slow, fast])[0].pool_id, "2")

    def test_impermanent_loss(self):
        self.assertEqual(impermanent_loss(1), 0)
        self.assertLess(impermanent_loss(4), 0)


if __name__ == "__main__":
    unittest.main()
