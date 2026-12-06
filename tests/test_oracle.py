import unittest
from src.cmc_oracle_monitor import evaluate_strike

class TestOracle(unittest.TestCase):
    def test_below_strike(self):
        res = evaluate_strike(80000.0, 120000.0)
        self.assertFalse(res['threshold_triggered'])
        self.assertEqual(res['distance_to_strike_pct'], 50.0)
    def test_above_strike(self):
        res = evaluate_strike(125000.0, 120000.0)
        self.assertTrue(res['threshold_triggered'])

if __name__ == '__main__':
    unittest.main()