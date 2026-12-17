#!/usr/bin/env python3
"""Unit tests for E-B4-01 (standard library only):  python3 -m unittest test_odb"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "E-B4-03"))
import ro_metrics as M  # noqa: E402
from odb_official import official_page  # noqa: E402
from odb_prepare import gt_from_orders, poly_bbox, truncated_units  # noqa: E402


class T(unittest.TestCase):
    def test_poly_bbox(self):
        self.assertEqual(poly_bbox([10, 20, 30, 20, 30, 40, 10, 40]), [10, 20, 30, 40])

    def test_sequence_gt(self):
        gt, ties = gt_from_orders([("b", 2), ("a", 1), ("c", 5)])
        self.assertEqual(ties, 0)
        self.assertEqual(gt, {"type": "sequence", "sequence": ["a", "b", "c"]})
        s = M.score_page(M.from_json(gt), ["a", "c", "b"])
        self.assertAlmostEqual(s["kendall-tau"], 1 / 3)

    def test_tie_is_unordered(self):
        gt, ties = gt_from_orders([("a", 1), ("b", 2), ("c", 2), ("d", 3)])
        self.assertEqual(ties, 1)
        g = M.from_json(gt)
        self.assertNotIn(("b", "c"), g.pairs)
        self.assertNotIn(("c", "b"), g.pairs)
        self.assertEqual(M.score_page(g, ["a", "c", "b", "d"])["exact"], 1)

    def test_truncated_units(self):
        page = {"extra": {"relation": [
            {"relation_type": "truncated", "source_anno_id": 1, "target_anno_id": 2},
            {"relation_type": "truncated", "source_anno_id": 2, "target_anno_id": 3},
            {"relation_type": "parent_son", "source_anno_id": 4, "target_anno_id": 5}]}}
        u = sorted(truncated_units(page, {"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}))
        self.assertEqual(u, [["1", "2", "3"], ["4"], ["5"]])

    def test_official_identity_and_swap(self):
        units = [{"key": 1, "members": ["a"]}, {"key": 2, "members": ["b"]}, {"key": 3, "members": ["c"]}]
        self.assertEqual(official_page(units, ["a", "b", "c"])[0], 0.0)
        # one adjacent swap = 2 substitutions in Levenshtein over 3 units
        self.assertAlmostEqual(official_page(units, ["b", "a", "c"])[0], 2 / 3)
        self.assertIsNone(official_page([], ["a"]))
        self.assertEqual(official_page(units[:1], ["a"])[0], 0.0)  # one unit: counted, edit 0

    def test_official_merged_unit_at_earliest_member(self):
        units = [{"key": 1, "members": ["a"]}, {"key": 2, "members": ["b1", "b2"]}, {"key": 4, "members": ["c"]}]
        # b2 read before a -> the merged unit comes first
        e, gt, pred = official_page(units, ["b2", "a", "b1", "c"])[:3]
        self.assertEqual(gt, [1, 2, 4])
        self.assertEqual(pred, [2, 1, 4])
        self.assertAlmostEqual(e, 2 / 3)


if __name__ == "__main__":
    unittest.main()
