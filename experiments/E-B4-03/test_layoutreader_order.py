"""Check gather_order: orders[k] is the item read k-th (layoutreader_infer.py, fixed 2026-12-18)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from layoutreader_infer import gather_order  # noqa: E402


class GatherOrder(unittest.TestCase):
    def test_identity(self):
        self.assertEqual(gather_order(["a", "b", "c"], [0, 1, 2]), ["a", "b", "c"])

    def test_cycle_differs_from_inverse(self):
        # orders = [2, 0, 1]: item 2 is read first, then item 0, then item 1.
        self.assertEqual(gather_order(["a", "b", "c"], [2, 0, 1]), ["c", "a", "b"])
        # the old (scatter) reading sorted items by orders and gave ["b", "c", "a"]
        scatter = [x for _, x in sorted(zip([2, 0, 1], ["a", "b", "c"]))]
        self.assertEqual(scatter, ["b", "c", "a"])

    def test_two_columns(self):
        # fed in naive top-to-bottom order: L1 R1 L2 R2; true order reads the left column first
        feed = ["L1", "R1", "L2", "R2"]
        self.assertEqual(gather_order(feed, [0, 2, 1, 3]), ["L1", "L2", "R1", "R2"])

    def test_rejects_non_permutation(self):
        with self.assertRaises(ValueError):
            gather_order(["a", "b", "c"], [0, 0, 2])


if __name__ == "__main__":
    unittest.main()
