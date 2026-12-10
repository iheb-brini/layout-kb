"""Unit tests for the shared Arabic-lines layer on tiny synthetic pages.

Run from experiments/shared/arabic_lines:  python -m unittest discover -s tests -v
Needs numpy and Pillow. No data, no GPU, no Java (cBAD is tested only for output parsing).
"""
import json
import math
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import alines as A  # noqa: E402
import prepare as P  # noqa: E402
import score as S  # noqa: E402


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def rot(poly, deg, c=(0, 0)):
    t = math.radians(deg)
    return [(c[0] + (x - c[0]) * math.cos(t) - (y - c[1]) * math.sin(t),
             c[1] + (x - c[0]) * math.sin(t) + (y - c[1]) * math.cos(t)) for x, y in poly]


class TestPoints(unittest.TestCase):
    def test_page_and_alto_points(self):
        self.assertEqual(A.parse_points("1,2 3,4"), [(1, 2), (3, 4)])
        self.assertEqual(A.parse_points("1 2 3 4"), [(1, 2), (3, 4)])
        self.assertEqual(A.parse_points("682,539 694,676 "), [(682, 539), (694, 676)])
        self.assertEqual(A.parse_points(""), [])

    def test_mask_area(self):
        # Pillow fill with outline: the closed rectangle 0..99 x 0..19 covers 100 x 20 pixels
        self.assertEqual(A.LineMask(rect(0, 0, 99, 19)).area, 2000)

    def test_intersection_and_touch(self):
        a, b = A.LineMask(rect(0, 0, 99, 19)), A.LineMask(rect(0, 20, 99, 39))
        self.assertEqual(A.intersection(a, b), 0)
        self.assertGreater(A.intersection(a, b, dilate=1), 0)   # adjacent rows touch
        c = A.LineMask(rect(0, 22, 99, 39))
        self.assertEqual(A.intersection(a, c, dilate=1), 0)     # 2 px gap: no touch
        d = A.LineMask(rect(50, 10, 149, 29))
        self.assertEqual(A.intersection(a, d), 50 * 10)


class TestAlto(unittest.TestCase):
    def test_read_alto_tags(self):
        alto = """<?xml version="1.0" encoding="UTF-8"?>
<alto xmlns="http://www.loc.gov/standards/alto/ns-v4#"><Description><sourceImageInformation>
<fileName>p.jpg</fileName></sourceImageInformation></Description>
<Tags><OtherTag ID="BT1" LABEL="Main"/><OtherTag ID="BT2" LABEL="MarginTextZone"/><OtherTag ID="LT1" LABEL="InterlinearLine"/></Tags>
<Layout><Page WIDTH="200" HEIGHT="100"><PrintSpace>
<TextBlock ID="b1" TAGREFS="BT1"><TextLine ID="l1" BASELINE="10 40 90 40"><Shape><Polygon POINTS="10 20 90 20 90 45 10 45"/></Shape></TextLine></TextBlock>
<TextBlock ID="b2" TAGREFS="BT2"><TextLine ID="l2" TAGREFS="LT1" BASELINE="150 10 150 90"><Shape><Polygon POINTS="140 10 155 10 155 90 140 90"/></Shape></TextLine></TextBlock>
</PrintSpace></Page></Layout></alto>"""
        with tempfile.TemporaryDirectory() as td:
            f = Path(td) / "a.xml"
            f.write_text(alto)
            pg = A.read_alto(f)
        self.assertEqual((pg["width"], pg["height"], pg["image"]), (200, 100, "p.jpg"))
        self.assertEqual([l["region_type"] for l in pg["lines"]], ["Main", "MarginTextZone"])
        self.assertEqual(pg["lines"][1]["line_type"], "InterlinearLine")
        self.assertEqual(pg["lines"][0]["baseline"], [(10, 40), (90, 40)])
        self.assertEqual(len(pg["lines"][1]["polygon"]), 4)
        self.assertTrue(P._alto_marg(pg["lines"][1]))


class TestDerived(unittest.TestCase):
    def test_baseline_of_rectangle(self):
        bl = A.baseline_from_polygon(rect(0, 0, 200, 40))
        self.assertGreaterEqual(len(bl), 2)
        ys = [y for _, y in bl]
        self.assertTrue(all(28 <= y <= 33 for y in ys), ys)     # 3/4 of the height from the top
        self.assertLess(min(x for x, _ in bl), 3)
        self.assertGreater(max(x for x, _ in bl), 197)

    def test_baseline_follows_rotation(self):
        bl = A.baseline_from_polygon(rot(rect(0, 0, 300, 30), 30, (150, 15)))
        ang = math.degrees(A.chord_angle(bl))
        self.assertAlmostEqual(ang, 30.0, delta=1.0)

    def test_band_from_baseline(self):
        poly = A.polygon_from_baseline([(0, 100), (100, 100)], 50)
        ys = [y for _, y in poly]
        self.assertEqual((min(ys), max(ys)), (70, 110))
        self.assertEqual(A.page_line_spacing([[(0, 0), (10, 0)], [(0, 40), (10, 40)], [(0, 80), (10, 80)]], 1000), 40)


class TestTags(unittest.TestCase):
    def test_curvature(self):
        self.assertAlmostEqual(A.line_curvature([(0, 0), (100, 0)]), 0.0)
        self.assertAlmostEqual(A.line_curvature([(0, 0), (50, 10), (100, 0)]), 0.05, delta=0.004)

    def test_orientation_spread(self):
        self.assertAlmostEqual(A.axial_spread_deg([0.0, math.pi]), 0.0, places=6)  # RTL = LTR
        self.assertAlmostEqual(A.axial_spread_deg([0.1, -0.1]), math.degrees(0.1), delta=0.05)
        self.assertGreater(A.axial_spread_deg([0.0, math.pi / 2]), 30)

    def test_marginal_share(self):
        lines = [{"polygon": rect(100, 100 + 40 * i, 600, 130 + 40 * i),
                  "baseline": [(100, 125 + 40 * i), (600, 125 + 40 * i)]} for i in range(10)]
        for x in (700, 760):   # two vertical side notes right of the block
            lines.append({"polygon": rect(x, 100, x + 30, 400), "baseline": [(x + 25, 100), (x + 25, 400)]})
        self.assertAlmostEqual(A.marginal_share(lines), 2 / 12)

    def test_difficulty_page(self):
        lines = [{"polygon": rect(0, 20 * i, 99, 20 * i + 19), "baseline": [(0, 20 * i + 15), (99, 20 * i + 15)]}
                 for i in range(5)]   # five stacked rows, each touching its neighbours
        d = A.difficulty(lines, page_height=1000)
        self.assertAlmostEqual(d["line_density"], 5.0)
        self.assertEqual(d["bucket"]["line_density"], "low")
        self.assertGreater(d["touching_rate"], 0.5)
        self.assertEqual(d["touching_rate_all_pairs"], 4 / 10)
        self.assertEqual(d["curvature"], 0.0)
        self.assertEqual(d["bucket"]["orientation_spread"], "low")
        d2 = A.difficulty(lines, 1000, polygons_annotated=False)
        self.assertIsNone(d2["touching_rate"])
        self.assertEqual(d2["bucket"]["touching_rate"], "na")

    def test_buckets(self):
        self.assertEqual(A.bucket("touching_rate", 0.09), "low")
        self.assertEqual(A.bucket("touching_rate", 0.10), "mid")
        self.assertEqual(A.bucket("touching_rate", 0.30), "high")


class TestPolygonMetrics(unittest.TestCase):
    G = [rect(0, 0, 99, 19), rect(0, 30, 99, 49)]

    def test_perfect(self):
        c = S.polygon_page_metrics(self.G, self.G, 200, 100)
        r = S.ratios(c)
        self.assertEqual((r["LIU"], r["DR"], r["RA"], r["FM"], r["PIU"]), (1.0, 1.0, 1.0, 1.0, 1.0))
        self.assertEqual((c["merges"], c["splits"]), (0, 0))

    def test_merge(self):
        c = S.polygon_page_metrics(self.G, [rect(0, 0, 99, 49)], 200, 100)
        self.assertEqual((c["merges"], c["merged_gt_lines"], c["splits"]), (1, 2, 0))
        r = S.ratios(c)
        self.assertEqual((r["LIU"], r["DR"], r["RA"]), (0.0, 0.0, 0.0))
        self.assertAlmostEqual(r["PIU"], 4000 / 5000)

    def test_split(self):
        c = S.polygon_page_metrics([rect(0, 0, 99, 19)], [rect(0, 0, 49, 19), rect(50, 0, 99, 19)], 200, 100)
        self.assertEqual((c["splits"], c["merges"]), (1, 0))
        r = S.ratios(c)
        self.assertEqual(r["LIU"], 0.0)            # 0 TP, 2 FP, 1 FN
        self.assertEqual(r["PIU"], 1.0)

    def test_threshold_and_counts(self):
        # pred shifted by 2 rows: IoU = 18*100 / (22*100) = 0.818 -> match; by 5 rows: 0.6 -> no match
        c = S.polygon_page_metrics([rect(0, 0, 99, 19)], [rect(0, 2, 99, 21)], 200, 100)
        self.assertEqual((c["liu_tp"], c["fm_matches"]), (1, 1))
        c = S.polygon_page_metrics([rect(0, 0, 99, 19)], [rect(0, 5, 99, 24)], 200, 100)
        self.assertEqual((c["liu_tp"], c["fm_matches"]), (0, 0))
        # extra pred line: RA halves, DR stays
        c = S.polygon_page_metrics([rect(0, 0, 99, 19)], [rect(0, 0, 99, 19), rect(0, 60, 99, 79)], 200, 100)
        r = S.ratios(c)
        self.assertEqual((r["DR"], r["RA"]), (1.0, 0.5))
        self.assertAlmostEqual(r["FM"], 2 / 3)
        self.assertAlmostEqual(r["LIU"], 1 / 2)

    def test_empty_prediction(self):
        c = S.polygon_page_metrics(self.G, [], 200, 100)
        r = S.ratios(c)
        self.assertEqual((r["LIU"], r["DR"], r["RA"], r["FM"], r["PIU"]), (0.0, 0.0, 0.0, 0.0, 0.0))

    def test_cbad_row_regex(self):
        row = "    0.9500,     0.8000,     0.8686, /w/gt/a.txt, /w/pred/a.txt"
        m = S.PAGE_ROW.match(row)
        self.assertEqual((m.group(1), m.group(3), m.group(6)), ("0.9500", "0.8686", "/w/pred/a.txt"))
        m = S.PAGE_ROW.match("      X            X           X  , /w/gt/b.txt, /w/pred/b.txt")
        self.assertEqual((m.group(4), m.group(6)), ("X", "/w/pred/b.txt"))


class TestSplitsAndIO(unittest.TestCase):
    def test_random_splits(self):
        pages = [{"page_id": f"p{i:03d}", "official": None} for i in range(50)]
        s1 = P.make_splits("rasm", pages, P.SPEC["rasm"])
        s2 = P.make_splits("rasm", pages, P.SPEC["rasm"])
        self.assertEqual(s1, s2)
        self.assertEqual(sorted(s1), ["fewshot", "fewshot_pool", "test", "val"])
        self.assertEqual((len(s1["val"]), len(s1["fewshot_pool"]), len(s1["test"])), (10, 20, 20))
        self.assertFalse(set(s1["test"]) & set(s1["fewshot_pool"]))
        for k in ("1", "3", "5"):
            self.assertEqual(sorted(s1["fewshot"][k]), ["s0", "s1", "s2"])
            for s in s1["fewshot"][k].values():
                self.assertEqual(len(s), int(k))
                self.assertTrue(set(s) <= set(s1["fewshot_pool"]))

    def test_official_splits_val_from_pool(self):
        pages = [{"page_id": f"t{i}", "official": "train"} for i in range(20)] + \
                [{"page_id": f"x{i}", "official": "test"} for i in range(10)]
        s = P.make_splits("vml-ahte", pages, P.SPEC["vml-ahte"])
        self.assertEqual((len(s["test"]), len(s["val"]), len(s["fewshot_pool"])), (10, 2, 18))
        self.assertFalse(set(s["val"]) & set(s["fewshot_pool"]))

    def test_page_roundtrip_and_score_cli(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            lines = [{"polygon": rect(0, 0, 99, 19), "baseline": [(0, 15), (99, 15)]},
                     {"polygon": rect(0, 30, 99, 49), "baseline": A.baseline_from_polygon(rect(0, 30, 99, 49)),
                      "derived": {"baseline": A.RULES["baseline_from_polygon"]}, "marginal": True}]
            (td / "gt").mkdir(); (td / "pred").mkdir()
            A.write_page(td / "gt" / "p1.xml", "p1.png", 200, 100, lines)
            pg = A.read_page(td / "gt" / "p1.xml")
            self.assertEqual(len(pg["lines"]), 2)
            self.assertEqual(sum(A.is_marginal_custom(l["custom"]) for l in pg["lines"]), 1)
            self.assertEqual([A.derived_fields(l["custom"]) for l in pg["lines"]].count({}), 1)
            # prediction: same polygons, no baselines (polygon-only method)
            A.write_page(td / "pred" / "p1.xml", "p1.png", 200, 100,
                         [{"polygon": l["polygon"], "baseline": []} for l in lines])
            (td / "splits.json").write_text(json.dumps({"test": ["p1", "p2"], "fewshot_pool": [], "val": [],
                                                        "fewshot": {}}))
            A.write_page(td / "gt" / "p2.xml", "p2.png", 200, 100, lines[:1])
            (td / "difficulty.json").write_text(json.dumps({
                "p1": {"blla_trained": True, "bucket": {t: "low" for t in A.TAGS}},
                "p2": {"blla_trained": False, "bucket": {t: "high" for t in A.TAGS}}}))
            subprocess.run([sys.executable, str(HERE / "score.py"), "--gt-dir", str(td / "gt"),
                            "--pred-dir", str(td / "pred"), "--split-file", str(td / "splits.json"),
                            "--out", str(td / "m.json"), "--no-cbad"], check=True, capture_output=True)
            m = json.loads((td / "m.json").read_text())
            o = m["aggregate"]["overall"]
            self.assertEqual(o["pages"], 2)
            # p1 perfect (2/2), p2 missing prediction (0/1) -> pooled LIU = 2 / (2 + 0 + 1)
            self.assertAlmostEqual(o["metric/line-iou"], 2 / 3)
            self.assertEqual(m["flags"]["pred_missing_pages"], 1)
            self.assertEqual(m["flags"]["pred_baselines_derived"], 2)
            self.assertTrue(m["flags"]["cbad_uses_derived_pred_baselines"])
            self.assertEqual(m["aggregate"]["blla_trained_false"]["pages"], 1)
            self.assertEqual(m["by_bucket"]["curvature"]["high"]["metric/line-iou"], 0.0)


if __name__ == "__main__":
    unittest.main()
