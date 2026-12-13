import unittest
from jev_utility import optimal_threshold
class CostTests(unittest.TestCase):
    def test_equal_finite_extreme_costs_do_not_overflow(self):
        self.assertEqual(optimal_threshold(1e308,1e308),0.5)
        self.assertEqual(optimal_threshold(0,1e308),0)
        self.assertEqual(optimal_threshold(1e308,0),1)

    def test_nonfinite_or_nonnumeric_costs_are_rejected(self):
        for cost in (float('nan'),float('inf'),True,'10'):
            with self.assertRaisesRegex(ValueError,'Invalid costs'):
                optimal_threshold(cost,1)
