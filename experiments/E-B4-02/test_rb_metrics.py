import unittest

from rb_metrics import ard, detokenize, page_bleu, word_order_from_pointers


class TestARD(unittest.TestCase):
    def test_identity(self):
        self.assertEqual(ard(list("abcd"), list("abcd")), 0.0)

    def test_swap(self):
        # a b c d vs b a c d: |0-1| + |1-0| = 2 over n = 4
        self.assertEqual(ard(list("abcd"), list("bacd")), 0.5)

    def test_omission_costs_n(self):
        # d missing: s = n = 4; others in place -> 4 / 4
        self.assertEqual(ard(list("abcd"), list("abc")), 1.0)

    def test_repeats_matched_by_occurrence(self):
        A = ["the", "cat", "the", "dog"]
        B = ["the", "the", "cat", "dog"]
        # the#1 0->0, cat 1->2, the#2 2->1, dog 3->3  => (0+1+1+0)/4
        self.assertEqual(ard(A, B), 0.5)

    def test_extra_repeat_in_A_is_omitted(self):
        self.assertEqual(ard(["x", "x"], ["x"]), (0 + 2) / 2)


class TestBLEU(unittest.TestCase):
    def test_perfect(self):
        t = "one two three four five".split()
        self.assertAlmostEqual(page_bleu(t, t), 1.0)

    def test_empty(self):
        self.assertEqual(page_bleu(["a"], []), 0.0)


class TestHelpers(unittest.TestCase):
    def test_detokenize(self):
        self.assertEqual(detokenize(["play", "##ing", "now", "##"]), ["playing", "now"])
        self.assertEqual(detokenize(["##x", "y"]), ["##x", "y"])

    def test_pointer_projection(self):
        wp_word = [0, 0, 1, 3]                  # word 2 had an invalid box, word 0 has 2 pieces
        self.assertEqual(word_order_from_pointers([3, 1, 2, 4], wp_word), [1, 0, 3])
        # 0 ([CLS]) and positions past the end clamp to the last piece, as in the official code
        self.assertEqual(word_order_from_pointers([0, 9, 1], wp_word), [3, 0])


if __name__ == "__main__":
    unittest.main()
