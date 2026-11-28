"""Unit tests for ro_metrics.py on tiny hand-checked cases.

Run:  python3 -m unittest -v test_ro_metrics      (from this folder; standard library only)
"""
import unittest

import ro_metrics as M


class TestTotalOrder(unittest.TestCase):
    def test_identity(self):
        s = M.score_page(M.from_sequence("abcd"), list("abcd"))
        self.assertEqual(s["n_pairs"], 6)
        self.assertEqual(s["kendall-tau"], 1.0)
        self.assertEqual(s["kendall-tau-distance"], 0.0)
        self.assertEqual(s["ro-edit-distance"], 0.0)
        self.assertEqual(s["exact"], 1)

    def test_reversed(self):
        s = M.score_page(M.from_sequence("abcd"), list("dcba"))
        self.assertEqual(s["kendall-tau"], -1.0)
        self.assertEqual(s["kendall-tau-distance"], 1.0)
        # lev(dcba, abcd) = 4: four substitutions, no cheaper alignment exists
        self.assertEqual(M.levenshtein(list("dcba"), list("abcd")), 4)
        self.assertEqual(s["ro-edit-distance"], 1.0)
        self.assertEqual(s["exact"], 0)

    def test_one_swap(self):
        # one adjacent swap of 4 items: 1 discordant pair of 6 -> tau = (5-1)/6
        s = M.score_page(M.from_sequence("abcd"), list("bacd"))
        self.assertEqual(s["discordant"], 1)
        self.assertAlmostEqual(s["kendall-tau"], 4 / 6)
        self.assertAlmostEqual(s["kendall-tau-distance"], 1 / 6)
        # bacd -> abcd needs 2 edits (substitute twice, or delete+insert)
        self.assertEqual(s["edit_sum"], 2)
        self.assertAlmostEqual(s["ro-edit-distance"], 0.5)

    def test_tau_matches_formula(self):
        # tau = 1 - 4*inv/(n(n-1)) for a total order
        gt = M.from_sequence(list("abcde"))
        pred = list("ebcda")  # inversions: e before b,c,d,a (4) + b,c,d before a (3) = 7
        s = M.score_page(gt, pred)
        self.assertEqual(s["discordant"], 7)
        self.assertAlmostEqual(s["kendall-tau"], 1 - 4 * 7 / (5 * 4))

    def test_single_item_not_scored(self):
        self.assertIsNone(M.score_page(M.from_sequence(["a"]), ["a"]))

    def test_missing_item_raises(self):
        with self.assertRaises(ValueError):
            M.score_page(M.from_sequence("abc"), list("ab"))

    def test_extra_pred_items_ignored(self):
        # items the GT does not order (e.g. images outside the ReadingOrder) may appear anywhere
        s = M.score_page(M.from_sequence("ab"), ["x", "a", "y", "b"])
        self.assertEqual(s["kendall-tau"], 1.0)
        self.assertEqual(s["exact"], 1)


class TestTree(unittest.TestCase):
    def test_ordered_groups(self):
        # Ordered[ a, Ordered[b, c], d ] is the total order a b c d
        gt = M.from_tree({"ordered": ["a", {"ordered": ["b", "c"]}, "d"]})
        self.assertEqual(gt.pairs, M.from_sequence("abcd").pairs)
        self.assertEqual(gt.chains, [list("abcd")])

    def test_unordered_group(self):
        # Ordered[ a, Unordered[b, c], d ]: a<b, a<c, b<d, c<d, a<d; b?c open
        gt = M.from_tree({"ordered": ["a", {"unordered": ["b", "c"]}, "d"]})
        self.assertEqual(gt.pairs, {("a", "b"), ("a", "c"), ("a", "d"), ("b", "d"), ("c", "d")})
        # no fully ordered group of size >= 2 except none: the top group is not fully ordered
        self.assertEqual(gt.chains, [])
        for pred in ("abcd", "acbd"):
            s = M.score_page(gt, list(pred))
            self.assertEqual(s["exact"], 1, pred)
            self.assertEqual(s["kendall-tau"], 1.0)
            self.assertIsNone(s["ro-edit-distance"])
        s = M.score_page(gt, list("bacd"))  # b before a breaks 1 of 5 pairs
        self.assertEqual(s["discordant"], 1)
        self.assertAlmostEqual(s["kendall-tau"], 3 / 5)

    def test_unordered_top_with_ordered_children(self):
        # Unordered[ Ordered[a,b], Ordered[c,d] ]: two independent chains (e.g. main text and marginalia)
        gt = M.from_tree({"unordered": [{"ordered": ["a", "b"]}, {"ordered": ["c", "d"]}]})
        self.assertEqual(gt.pairs, {("a", "b"), ("c", "d")})
        self.assertEqual(gt.chains, [["a", "b"], ["c", "d"]])
        s = M.score_page(gt, list("cadb"))
        self.assertEqual(s["exact"], 1)
        self.assertEqual(s["ro-edit-distance"], 0.0)
        s = M.score_page(gt, list("bacd"))
        self.assertEqual(s["discordant"], 1)
        self.assertAlmostEqual(s["kendall-tau"], 0.0)
        self.assertAlmostEqual(s["ro-edit-distance"], 2 / 4)

    def test_duplicate_leaf_rejected(self):
        with self.assertRaises(ValueError):
            M.from_tree({"ordered": ["a", "b", "a"]})


class TestEdges(unittest.TestCase):
    def test_path_and_branch(self):
        # chain t1 -> x -> y ; branch t2 -> u, t2 -> v ; lone item p
        items = ["t1", "x", "y", "t2", "u", "v", "p"]
        gt = M.from_edges(items, [("t1", "x"), ("x", "y"), ("t2", "u"), ("t2", "v")])
        self.assertEqual(gt.pairs, {("t1", "x"), ("x", "y"), ("t1", "y"), ("t2", "u"), ("t2", "v")})
        self.assertEqual(gt.chains, [["t1", "x", "y"]])
        s = M.score_page(gt, ["p", "t2", "v", "u", "t1", "x", "y"])
        self.assertEqual(s["exact"], 1)
        s = M.score_page(gt, ["y", "x", "t1", "u", "t2", "v", "p"])
        # t1<x, x<y, t1<y all broken (3), t2<u broken (1), t2<v kept
        self.assertEqual(s["discordant"], 4)
        self.assertAlmostEqual(s["kendall-tau"], (1 - 4) / 5)

    def test_cycle_rejected(self):
        with self.assertRaises(ValueError):
            M.from_edges(["a", "b"], [("a", "b"), ("b", "a")])


class TestRestrictAndAggregate(unittest.TestCase):
    def test_restrict(self):
        gt = M.from_sequence("abcd").restrict(["a", "c", "d"])
        self.assertEqual(gt.pairs, {("a", "c"), ("a", "d"), ("c", "d")})
        self.assertEqual(gt.chains, [["a", "c", "d"]])

    def test_aggregate(self):
        p1 = M.score_page(M.from_sequence("ab"), list("ab"))        # tau 1, 1 pair
        p2 = M.score_page(M.from_sequence("abc"), list("cba"))      # tau -1, 3 pairs
        agg = M.aggregate([p1, p2, None])
        self.assertEqual(agg["pages_scored"], 2)
        self.assertEqual(agg["pages_no_pairs"], 1)
        self.assertAlmostEqual(agg["kendall-tau"], 0.0)
        self.assertAlmostEqual(agg["micro"]["kendall-tau"], (4 - 2 * 3) / 4)
        self.assertAlmostEqual(agg["exact-order-rate"], 0.5)
        # edit: ab/ab = 0 of 2, cba vs abc = 2 of 3 -> macro (0 + 2/3)/2, micro 2/5
        self.assertAlmostEqual(agg["ro-edit-distance"], (0 + 2 / 3) / 2)
        self.assertAlmostEqual(agg["micro"]["ro-edit-distance"], 2 / 5)

    def test_json_roundtrip(self):
        for d in ({"type": "sequence", "sequence": ["a", "b"]},
                  {"type": "tree", "tree": {"ordered": ["a", {"unordered": ["b", "c"]}]}},
                  {"type": "edges", "items": ["a", "b", "c"], "edges": [["a", "b"]]}):
            gt = M.from_json(d)
            self.assertTrue(gt.pairs)


if __name__ == "__main__":
    unittest.main()
