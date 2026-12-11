"""Unit tests for ro_rules.py and the PAGE / image-header parts of ro_data.py (tiny synthetic inputs).

Run:  python3 -m unittest -v test_ro_rules_data      (from this folder; standard library only)
"""
import os
import struct
import tempfile
import unittest
from collections import Counter

import json

import pvl_match
import ro_data
import ro_metrics
import ro_rules


def items(*boxes):
    return [{"id": name, "bbox": list(bb)} for name, bb in boxes]


# Two-column page with a full-width title on top and a full-width footer-like block at the bottom.
# Left column paragraphs L1, L2; right column R1, R2. The right column starts slightly lower than the
# left one, and L2 / R1 share a y-range, so a global y-sort interleaves the columns.
TWO_COL = items(
    ("T", (100, 50, 900, 100)),
    ("L1", (100, 150, 480, 400)), ("L2", (100, 420, 480, 700)),
    ("R1", (520, 380, 900, 600)), ("R2", (520, 620, 900, 750)),
    ("F", (100, 800, 900, 850)),
)


class TestRules(unittest.TestCase):
    def test_naive(self):
        self.assertEqual(ro_rules.order(TWO_COL, "naive"), ["T", "L1", "R1", "L2", "R2", "F"])

    def test_columns(self):
        self.assertEqual(ro_rules.order(TWO_COL, "columns"), ["T", "L1", "L2", "R1", "R2", "F"])

    def test_columns_rtl(self):
        self.assertEqual(ro_rules.order(TWO_COL, "columns-rtl"), ["T", "R1", "R2", "L1", "L2", "F"])

    def test_xycut(self):
        # y-projection: T | (L1 L2 R1 R2 overlap 150..750) | F  -> inside the middle band, x-cut at 480/520
        self.assertEqual(ro_rules.order(TWO_COL, "xycut"), ["T", "L1", "L2", "R1", "R2", "F"])
        self.assertEqual(ro_rules.order(TWO_COL, "xycut-rtl"), ["T", "R1", "R2", "L1", "L2", "F"])

    def test_xycut_fallback_overlap(self):
        # two overlapping boxes: no cut either way -> naive
        its = items(("b", (10, 20, 50, 60)), ("a", (0, 0, 40, 40)))
        self.assertEqual(ro_rules.order(its, "xycut"), ["a", "b"])

    def test_rtl_single_column_lines(self):
        # one column of lines: RTL mirroring must not change a top-to-bottom order
        its = items(("l2", (0, 30, 100, 40)), ("l1", (0, 10, 100, 20)), ("l3", (5, 50, 95, 60)))
        for m in ("naive", "naive-rtl", "xycut-rtl", "columns-rtl"):
            self.assertEqual(ro_rules.order(its, m), ["l1", "l2", "l3"], m)

    def test_ties_use_input_position_not_id(self):
        its = items(("z", (0, 0, 10, 10)), ("a", (0, 0, 10, 10)))
        self.assertEqual(ro_rules.order(its, "naive"), ["z", "a"])

    def test_all_methods_permute(self):
        for m in ("naive", "xycut", "columns", "naive-rtl", "xycut-rtl", "columns-rtl"):
            out = ro_rules.order(TWO_COL, m)
            self.assertEqual(sorted(out), sorted(i["id"] for i in TWO_COL), m)


PAGE_XML = """<?xml version="1.0" encoding="UTF-8"?>
<PcGts xmlns="http://schema.primaresearch.org/PAGE/gts/pagecontent/2019-07-15">
  <Metadata><Creator>test</Creator></Metadata>
  <Page imageFilename="p.png" imageWidth="1000" imageHeight="900">
    <ReadingOrder>
      <OrderedGroup id="g0">
        <RegionRefIndexed index="2" regionRef="r3"/>
        <RegionRefIndexed index="0" regionRef="r1"/>
        <UnorderedGroupIndexed index="1" id="g1">
          <RegionRef regionRef="r2"/>
          <OrderedGroup id="g2">
            <RegionRefIndexed index="0" regionRef="m1"/>
            <RegionRefIndexed index="1" regionRef="m2"/>
          </OrderedGroup>
        </UnorderedGroupIndexed>
        <RegionRefIndexed index="3" regionRef="ghost"/>
        <RegionRefIndexed index="4" regionRef="r1"/>
      </OrderedGroup>
    </ReadingOrder>
    <TextRegion id="r1"><Coords points="10,10 100,10 100,50 10,50"/></TextRegion>
    <TextRegion id="r2"><Coords points="10,60 100,60 100,90 10,90"/></TextRegion>
    <TextRegion id="r3"><Coords points="10,100 100,100 100,150 10,150"/></TextRegion>
    <TextRegion id="m1" type="marginalia"><Coords points="200,60 250,60 250,70 200,70"/></TextRegion>
    <TextRegion id="m2" type="marginalia"><Coords points="200,80 250,80 250,90 200,90"/></TextRegion>
    <ImageRegion id="i1"><Coords points="300,300 400,300 400,400 300,400"/></ImageRegion>
  </Page>
</PcGts>
"""


class TestPage(unittest.TestCase):
    def test_parse_reading_order(self):
        with tempfile.TemporaryDirectory() as d:
            x = os.path.join(d, "p.xml")
            with open(x, "w") as f:
                f.write(PAGE_XML)
            with open(os.path.join(d, "p.png"), "wb") as f:
                f.write(b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR"
                        + struct.pack(">II", 1000, 900) + b"\x08\x02\x00\x00\x00")
            st = Counter()
            p = ro_data.parse_page_xml(x, st)
            self.assertEqual(st["ro_ref_unknown"], 1)      # ghost
            self.assertEqual(st["ro_ref_duplicate"], 1)    # second r1
            self.assertEqual(p["tree"], {"ordered": ["r1", {"unordered": ["r2", {"ordered": ["m1", "m2"]}]}, "r3"]})
            self.assertEqual(p["regions"]["m1"][1], [200.0, 60.0, 250.0, 70.0])
            gt = ro_metrics.from_tree(p["tree"])
            self.assertIn(("r1", "m2"), gt.pairs)
            self.assertIn(("m1", "m2"), gt.pairs)
            self.assertNotIn(("r2", "m1"), gt.pairs)
            self.assertNotIn(("m1", "r2"), gt.pairs)
            self.assertEqual(gt.chains, [["m1", "m2"]])
            recs = list(ro_data.page_records([x], "t", "gold", "latin", d, st))
            self.assertEqual(len(recs), 1)
            self.assertEqual(sorted(i["id"] for i in recs[0]["items"]), ["m1", "m2", "r1", "r2", "r3"])
            self.assertEqual(recs[0]["image"], os.path.join(d, "p.png"))
            self.assertEqual(ro_data.image_size(os.path.join(d, "p.png")), (1000, 900))

    def test_transkribus_custom_reading_order(self):
        # cBAD 2019 style: no ReadingOrder element, order only in custom="readingOrder {index:N;}"
        xml = """<?xml version="1.0" encoding="UTF-8"?>
<PcGts xmlns="http://schema.primaresearch.org/PAGE/gts/pagecontent/2013-07-15">
  <Page imageFilename="p.jpg" imageWidth="100" imageHeight="200">
    <TextRegion id="b" custom="readingOrder {index:1;} structure {type:Handwritten\\u0020text;}">
      <Coords points="0,100 50,100 50,150 0,150"/>
      <TextLine id="l1" custom="readingOrder {index:0;}"><Coords points="0,100 50,100 50,110 0,110"/></TextLine>
    </TextRegion>
    <TextRegion id="a" custom="readingOrder {index:0;}"><Coords points="0,0 50,0 50,50 0,50"/></TextRegion>
    <TextRegion id="c" custom="readingOrder {index:2;}"><Coords points="60,0 90,0 90,50 60,50"/></TextRegion>
  </Page>
</PcGts>
"""
        with tempfile.TemporaryDirectory() as d:
            x = os.path.join(d, "p.xml")
            with open(x, "w") as f:
                f.write(xml)
            st = Counter()
            self.assertIsNone(ro_data.parse_page_xml(x, st)["tree"])          # off by default
            p = ro_data.parse_page_xml(x, st, custom_ro=True)
            self.assertEqual(p["tree"], {"ordered": ["a", "b", "c"]})
            self.assertEqual(st["ro_source:transkribus-custom-attr"], 1)
            self.assertEqual(p["doc_order"], ["b", "a", "c"])

    def test_jpeg_size(self):
        # minimal JPEG header: SOI, APP0 (len 16), SOF0 with height 300, width 200
        app0 = b"\xff\xe0" + struct.pack(">H", 16) + b"JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00"
        sof0 = b"\xff\xc0" + struct.pack(">HBHH", 11, 8, 300, 200) + b"\x01\x01\x11\x00"
        with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as f:
            f.write(b"\xff\xd8" + app0 + sof0 + b"\xff\xd9")
        try:
            self.assertEqual(ro_data.image_size(f.name), (200, 300))
        finally:
            os.unlink(f.name)

    def test_shuffle_is_deterministic(self):
        its = [{"id": str(i)} for i in range(20)]
        self.assertEqual(ro_data.shuffled(its, "page-a"), ro_data.shuffled(its, "page-a"))
        self.assertNotEqual([i["id"] for i in ro_data.shuffled(its, "page-a")], [i["id"] for i in its])


class TestPvlMatch(unittest.TestCase):
    def test_iou_and_greedy_match(self):
        self.assertAlmostEqual(pvl_match.iou([0, 0, 10, 10], [5, 0, 15, 10]), 50 / 150)
        gt = items(("a", (0, 0, 100, 100)), ("b", (0, 200, 100, 300)), ("c", (500, 500, 600, 600)))
        blocks = [{"rank": 0, "bbox": [0, 195, 100, 300]}, {"rank": 1, "bbox": [0, 0, 100, 90]},
                  {"rank": 2, "bbox": [0, 0, 100, 100]}]  # block 2 is the better match for a
        pairs = pvl_match.match(gt, blocks, 0.5)
        self.assertEqual(pairs, {0: 2, 1: 0})  # c unmatched

    def test_rows(self):
        with tempfile.TemporaryDirectory() as d:
            page = {"dataset": "t", "page_id": "p1", "script": "latin",
                    "items": items(("a", (0, 0, 100, 100)), ("b", (0, 200, 100, 300)), ("c", (500, 500, 600, 600))),
                    "gt": {"type": "sequence", "sequence": ["a", "b", "c"]}}
            pages = os.path.join(d, "pages.jsonl")
            with open(pages, "w") as f:
                f.write(json.dumps(page) + "\n")
            import hashlib
            key = hashlib.sha1(b"t/p1").hexdigest()
            os.makedirs(os.path.join(d, "raw", key))
            res = {"res": {"parsing_res_list": [{"block_bbox": [0, 200, 100, 300], "block_label": "text"},
                                                {"block_bbox": [0, 0, 100, 100], "block_label": "text"}]}}
            with open(os.path.join(d, "raw", key, "p1_res.json"), "w") as f:
                json.dump(res, f)
            out = os.path.join(d, "pvl.jsonl")
            import sys
            argv = sys.argv
            sys.argv = ["pvl_match.py", "--pages", pages, "--raw-dir", os.path.join(d, "raw"), "--out", out]
            try:
                pvl_match.main()
            finally:
                sys.argv = argv
            with open(out) as f:
                rows = [json.loads(line) for line in f]
            pvl = rows[0]
            self.assertEqual(pvl["order"], ["b", "a"])
            self.assertEqual(pvl["match"], {"gt_items": 3, "matched": 2, "pred_blocks": 2})
            gt = ro_metrics.from_json(page["gt"]).restrict(pvl["subset"])
            s = ro_metrics.score_page(gt, pvl["order"])
            self.assertEqual(s["kendall-tau"], -1.0)
            naive = [r for r in rows if r["method"] == "naive@pvl-matched"][0]
            self.assertEqual(naive["order"], ["a", "b"])


class TestAraMS(unittest.TestCase):
    def test_anchor_edges(self):
        def rec(uid, idx, typ, y, anchor=None, text=""):
            return {"line_uid": uid, "book_id": "book_1", "page_id": "book_1_page_001", "page_image": "images/p.png",
                    "line_idx": idx, "line_type": typ, "split": "test", "text": {"gt_raw": text},
                    "geometry": {"bounding_box": {"x": 10, "y": y, "w": 100, "h": 8}},
                    "margin_anchor": anchor, "review": {"deleted": False}}
        recs = [rec("L0", 0, "main", 10, text="first"), rec("L1", 1, "main", 30, text="second"),
                rec("L2", 2, "main", 50, text="third"),
                rec("M0", 3, "margin", 20, anchor={"line": 0, "before": "first", "after": "second"}),
                rec("M1", 4, "margin", 60, anchor=None),
                dict(rec("X", 5, "main", 70), review={"deleted": True})]
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "annotations"))
            os.makedirs(os.path.join(d, "images"))
            with open(os.path.join(d, "annotations", "book_1_unified.json"), "w") as f:
                json.dump(recs, f)
            with open(os.path.join(d, "images", "p.png"), "wb") as f:
                f.write(b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR" + struct.pack(">II", 300, 400))

            class A:
                splits = "test"
            st = Counter()
            pages = list(ro_data.prep_arams(d, A, st))
            self.assertEqual(len(pages), 1)
            pg = pages[0]
            self.assertEqual((pg["width"], pg["height"]), (300, 400))
            self.assertEqual(st["lines_deleted_skipped"], 1)
            self.assertEqual(st["anchor_resolved_line_idx_text_match"], 1)
            self.assertEqual(st["margin_lines_unanchored"], 1)
            gt = ro_metrics.from_json(pg["gt"])
            self.assertEqual(gt.chains, [["L0", "L1", "L2"]])
            self.assertIn(("L0", "M0"), gt.pairs)
            self.assertIn(("M0", "L2"), gt.pairs)
            self.assertFalse(any("M1" in p for p in gt.pairs))


if __name__ == "__main__":
    unittest.main()
