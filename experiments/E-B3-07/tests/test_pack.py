#!/usr/bin/env python3
"""Unit tests for E-B3-07 (numpy + PIL; torch parts are skipped when torch is absent).

Run: python3 -m unittest discover -s experiments/E-B3-07/tests -v
"""
import json
import math
import random
import sys
import tempfile
import unittest
from collections import deque
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import cc_loss  # noqa: E402
import pagexml  # noqa: E402
import postprocess as pp  # noqa: E402


# ---------------------------------------------------------------- references (slow, obvious)
def bfs_label(mask, conn=8):
    H, W = mask.shape
    lab = np.zeros((H, W), int)
    nbs = [(dy, dx) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if (dy, dx) != (0, 0)]
    if conn == 4:
        nbs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    n = 0
    for y in range(H):
        for x in range(W):
            if mask[y, x] and not lab[y, x]:
                n += 1
                q = deque([(y, x)]); lab[y, x] = n
                while q:
                    cy, cx = q.popleft()
                    for dy, dx in nbs:
                        ny, nx = cy + dy, cx + dx
                        if 0 <= ny < H and 0 <= nx < W and mask[ny, nx] and not lab[ny, nx]:
                            lab[ny, nx] = n; q.append((ny, nx))
    return lab, n


def same_partition(a, b):
    if (a > 0).tolist() != (b > 0).tolist():
        return False
    pairs = set(zip(a[a > 0].tolist(), b[b > 0].tolist()))
    return len(pairs) == len(set(a[a > 0].tolist())) == len(set(b[b > 0].tolist()))


def ref_critical(obj, other):
    """Per-component reference of the critical-component definition (cc_loss docstring)."""
    mist = obj & ~other
    correct, _ = bfs_label(obj & other, 8)
    ml, n = bfs_label(mist, 8)
    out = np.zeros(obj.shape, bool)
    H, W = obj.shape
    for i in range(1, n + 1):
        ys, xs = np.nonzero(ml == i)
        touch = set()
        for y, x in zip(ys, xs):
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    ny, nx = y + dy, x + dx
                    if 0 <= ny < H and 0 <= nx < W and correct[ny, nx]:
                        touch.add(correct[ny, nx])
        if len(touch) != 1:
            out[ml == i] = True
    return out


def blobs(rng, H, W, k, rmax):
    yy, xx = np.mgrid[:H, :W]
    m = np.zeros((H, W), bool)
    for _ in range(k):
        cy, cx, r = rng.integers(0, H), rng.integers(0, W), rng.integers(1, rmax)
        m |= (yy - cy) ** 2 + ((xx - cx) / 3.0) ** 2 <= r * r
    return m


def bar(H, W, y0, y1, x0, x1):
    m = np.zeros((H, W), bool)
    m[y0:y1, x0:x1] = True
    return m


# ---------------------------------------------------------------- tests
class TestLabel(unittest.TestCase):
    def test_random_masks_match_bfs(self):
        rng = np.random.default_rng(0)
        for it in range(40):
            H, W = rng.integers(1, 40), rng.integers(1, 40)
            m = rng.random((H, W)) < rng.uniform(0.1, 0.7)
            for conn in (4, 8):
                a, na = pp.label(m, conn)
                b, nb = bfs_label(m, conn)
                self.assertEqual(na, nb, f"iter {it} conn {conn}")
                self.assertTrue(same_partition(a, b), f"iter {it} conn {conn}")

    def test_diagonal_and_empty(self):
        m = np.eye(5, dtype=bool)
        self.assertEqual(pp.label(m, 8)[1], 1)
        self.assertEqual(pp.label(m, 4)[1], 5)
        self.assertEqual(pp.label(np.zeros((3, 3), bool))[1], 0)
        lab, n = pp.label(np.ones((4, 7), bool))
        self.assertEqual(n, 1); self.assertTrue((lab == 1).all())

    def test_u_shape_joins_late(self):
        m = np.zeros((6, 7), bool)
        m[:, 0] = m[:, 6] = True; m[5, :] = True
        self.assertEqual(pp.label(m)[1], 1)


class TestPostprocess(unittest.TestCase):
    P = dict(min_area_px=10, min_len_px=20, bin_px=10, frac=0.75, merge_dist_px=30)

    def test_two_bars_rtl_baseline(self):
        m = bar(200, 300, 40, 60, 20, 280) | bar(200, 300, 120, 140, 20, 280)
        lines, st = pp.extract_lines(m.astype(float), 1.0, 300, 200, **self.P)
        self.assertEqual(len(lines), 2)
        for ln, (top, bot) in zip(lines, [(40, 59), (120, 139)]):
            b = np.array(ln["baseline"])
            self.assertGreater(b[0, 0], b[-1, 0], "baseline must run right to left")
            exp = top + 0.75 * (bot - top)
            self.assertTrue(np.all(np.abs(b[:, 1] - exp) <= 1.5), (b, exp))
            poly = np.array(ln["polygon"])
            self.assertLessEqual(poly[:, 1].min(), top); self.assertGreaterEqual(poly[:, 1].max(), bot)
            self.assertLessEqual(poly[:, 0].min(), 20.5); self.assertGreaterEqual(poly[:, 0].max(), 278.5)

    def test_scale_back_to_full_size(self):
        m = bar(100, 150, 20, 30, 10, 140)
        lines, _ = pp.extract_lines(m, 0.5, 300, 200, **self.P)
        b = np.array(lines[0]["baseline"])
        self.assertAlmostEqual(b[:, 0].max(), 139 / 0.5, delta=3)
        self.assertTrue(np.all(np.abs(b[:, 1] - (20 + 0.75 * 9) / 0.5) <= 3))

    def test_specks_and_short_dropped(self):
        m = bar(100, 200, 20, 35, 10, 190)
        m[60:62, 50:52] = True             # 4 px speck: area filter
        m[80:90, 100:112] = True           # 12 px long blob: length filter (min_len 20)
        lines, st = pp.extract_lines(m, 1.0, 200, 100, **self.P)
        self.assertEqual(len(lines), 1)
        self.assertEqual(st["dropped_short"], 1)

    def test_rotated_line(self):
        H, W = 300, 300
        yy, xx = np.mgrid[:H, :W]
        ang = math.radians(30)
        a = np.array([math.cos(ang), math.sin(ang)]); n = np.array([-a[1], a[0]])
        t = (xx - 150) * a[0] + (yy - 150) * a[1]
        u = (xx - 150) * n[0] + (yy - 150) * n[1]
        m = (np.abs(t) <= 100) & (u >= -8) & (u <= 8)
        lines, _ = pp.extract_lines(m, 1.0, W, H, **self.P)
        self.assertEqual(len(lines), 1)
        b = np.array(lines[0]["baseline"])
        d = b[0] - b[-1]                               # rtl: first point is the right end
        self.assertAlmostEqual(math.degrees(math.atan2(d[1], d[0])), 30, delta=2)
        ub = (b[:, 0] - 150) * n[0] + (b[:, 1] - 150) * n[1]
        self.assertTrue(np.all(np.abs(ub - (-8 + 0.75 * 16)) <= 1.5), ub)

    def test_curved_line_follows_curve(self):
        H, W = 200, 400
        yy, xx = np.mgrid[:H, :W]
        center = 100 + 25 * np.sin(xx / 400 * math.pi)
        m = (np.abs(yy - center) <= 6) & (xx >= 20) & (xx < 380)
        lines, _ = pp.extract_lines(m, 1.0, W, H, **dict(self.P, bin_px=8))
        b = np.array(lines[0]["baseline"])
        exp = 100 + 25 * np.sin(b[:, 0] / 400 * math.pi) - 6 + 0.75 * 12
        self.assertLess(np.abs(b[:, 1] - exp).max(), 3.5)

    def test_merge_end_to_end_not_stacked(self):
        m = bar(200, 400, 50, 62, 20, 180) | bar(200, 400, 52, 64, 200, 380)   # gap 20 px
        m |= bar(200, 400, 120, 132, 20, 180)                                    # stacked below
        lines, st = pp.extract_lines(m, 1.0, 400, 200, **self.P)
        self.assertEqual(st["merged"], 1)
        self.assertEqual(len(lines), 2)
        lens = sorted(np.ptp(np.array(ln["baseline"])[:, 0]) for ln in lines)
        self.assertGreater(lens[1], 340)
        no, st2 = pp.extract_lines(m, 1.0, 400, 200, **dict(self.P, merge_dist_px=0))
        self.assertEqual(len(no), 3)

    def test_calibration(self):
        poly = [(0, 10), (100, 10), (100, 30), (0, 30)]
        base = [(0, 25), (100, 25)]
        f = pp.baseline_fractions(poly, base)
        self.assertTrue(f and all(abs(x - 0.75) < 1e-6 for x in f), f)
        self.assertEqual(pp.baseline_fractions(poly, [(5, 5), (5, 5)]), [])


class TestCritical(unittest.TestCase):
    def test_bridge_is_merge_critical(self):
        gt = bar(30, 60, 5, 10, 5, 55) | bar(30, 60, 18, 23, 5, 55)
        pred = gt.copy(); pred[10:18, 28:31] = True                 # bridge between the two lines
        pred[23:25, 10:20] = True                                    # fringe: not critical
        c = cc_loss.critical_components(pred, gt)
        self.assertTrue(c[12, 29]); self.assertFalse(c[24, 15])
        w = cc_loss.critical_mask(pred, gt, beta=0.0)
        self.assertEqual(float(w[12, 29]), 1.0); self.assertEqual(float(w[24, 15]), 0.0)

    def test_gap_is_split_critical(self):
        gt = bar(20, 60, 5, 12, 5, 55)
        pred = gt.copy(); pred[5:12, 30:33] = False                  # cuts the line in two
        pred[5:7, 10:14] = False                                     # nick at the top: not critical
        c = cc_loss.critical_components(gt, pred)
        self.assertTrue(c[8, 31]); self.assertFalse(c[5, 11])
        self.assertEqual(float(cc_loss.critical_mask(pred, gt, beta=0.0)[8, 31]), 0.0)
        self.assertEqual(float(cc_loss.critical_mask(pred, gt, beta=1.0)[8, 31]), 1.0)

    def test_missed_line_and_false_line(self):
        gt = bar(20, 40, 2, 5, 2, 38)
        pred = bar(20, 40, 12, 15, 2, 38)
        self.assertTrue(cc_loss.critical_components(gt, pred)[3, 20])    # whole GT line missed
        self.assertTrue(cc_loss.critical_components(pred, gt)[13, 20])   # whole false line

    def test_random_against_reference(self):
        rng = np.random.default_rng(1)
        for it in range(25):
            H, W = int(rng.integers(8, 40)), int(rng.integers(8, 40))
            gt = blobs(rng, H, W, 4, 6)
            pred = blobs(rng, H, W, 4, 6) | (gt & (rng.random((H, W)) < 0.8))
            for o, t in ((gt, pred), (pred, gt)):
                self.assertTrue(np.array_equal(cc_loss.critical_components(o, t), ref_critical(o, t)), f"iter {it}")

    def test_batch_and_dice(self):
        rng = np.random.default_rng(2)
        p = rng.random((3, 16, 16)) < 0.5
        t = rng.random((3, 16, 16)) < 0.5
        b = cc_loss.critical_batch(p, t, 0.0)
        self.assertEqual(b.shape, (3, 16, 16))
        for i in range(3):
            self.assertTrue(np.array_equal(b[i], cc_loss.critical_mask(p[i], t[i], 0.0)))
        self.assertAlmostEqual(float(cc_loss.dice_loss(t.astype(float), t.astype(float))), 0.0, places=6)

    def test_torch_loss(self):
        try:
            import torch
        except ImportError:
            self.skipTest("torch not installed here")
        logits = torch.zeros(1, 1, 4, 4); y = torch.ones(1, 1, 4, 4)
        crit = torch.zeros(1, 1, 4, 4); crit[..., 0, 0] = 1
        v = cc_loss.connectivity_loss(logits, y, crit, alpha=1.0)
        self.assertAlmostEqual(float(v), math.log(2) / 16, places=5)


class TestPageXml(unittest.TestCase):
    def test_roundtrip_and_kraken_json(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            lines = [{"polygon": [(1, 2), (50, 2), (50, 20), (1, 20)], "baseline": [(50, 15), (1, 15)]},
                     {"polygon": [], "baseline": [(5, 40), (60, 42)]}]
            n = pagexml.write_page(d / "p.xml", "/abs/p.png", 100, 80, lines)
            self.assertEqual(n, 2)
            r = pagexml.read_page(d / "p.xml")
            self.assertEqual((r["image"], r["width"], r["height"]), ("/abs/p.png", 100, 80))
            self.assertEqual(r["lines"][0]["baseline"], [(50.0, 15.0), (1.0, 15.0)])
            self.assertGreaterEqual(len(r["lines"][1]["polygon"]), 4)    # band around a bare baseline
            (d / "k.json").write_text(json.dumps({"type": "baselines", "lines": [
                {"baseline": [[1, 2], [3, 4]], "boundary": [[0, 0], [4, 0], [4, 5], [0, 5]]},
                {"baseline": [[9, 9]]}]}))
            kl = pagexml.kraken_json_lines(d / "k.json")
            self.assertEqual(len(kl), 1); self.assertEqual(len(kl[0]["polygon"]), 4)

    def test_postprocess_cli_files(self):
        from PIL import Image
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            m = (bar(100, 200, 20, 35, 10, 190) * 255).astype(np.uint8)
            Image.fromarray(m).save(d / "pg.png")
            (d / "pg.json").write_text(json.dumps({"scale": 0.5, "width": 400, "height": 200, "image": "/x/pg.png"}))
            (d / "ids.txt").write_text("pg\n")
            ns = type("A", (), dict(prob_dir=str(d), ids=str(d / "ids.txt"), out_dir=str(d / "xml"),
                                    calib=None, no_merge=False, **{k: None for k in pp.DEFAULTS}))
            self.assertEqual(pp.cmd_lines(ns), 0)
            r = pagexml.read_page(d / "xml" / "pg.xml")
            self.assertEqual(len(r["lines"]), 1)
            self.assertGreater(max(x for x, _ in r["lines"][0]["baseline"]), 370)


if __name__ == "__main__":
    random.seed(0)
    unittest.main()
