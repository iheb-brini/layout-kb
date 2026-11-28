#!/usr/bin/env python3
"""Turn PaddleOCR-VL page results into prediction rows for score.py (standard library only).

PaddleOCR-VL orders its *own* blocks. We match GT items to its blocks one-to-one, greedily by IoU
(highest first, IoU >= --iou), and score the order of the matched GT items only:
  - order of a matched GT item = index of its block in `parsing_res_list`
    (PaddleOCR-VL.en.md: "The list order is the reading order after parsing");
  - the GT is restricted to the matched items (score.py, `subset`);
  - `match` records GT items, matched items and predicted blocks, so the match rate is reported.
For reference, the same matched subsets are also ordered by `naive` and `columns` (ro_rules.py;
plus their -rtl variants on Arabic-script pages),
so the parser can be compared with the rules on exactly the same items.

    python3 -I pvl_match.py --pages pages.jsonl --raw-dir <pvl out>/raw_json/<dataset> --out pvl.jsonl [--iou 0.5]
"""
import argparse
import glob
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ro_rules  # noqa: E402


def iou(a, b):
    ix = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    inter = ix * iy
    ua = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter
    return inter / ua if ua > 0 else 0.0


def load_blocks(d):
    files = sorted(glob.glob(os.path.join(d, "*_res.json"))) or \
        sorted(f for f in glob.glob(os.path.join(d, "*.json")) if not f.endswith("source.json"))
    if not files:
        return None
    raw = json.load(open(files[0], encoding="utf-8"))
    raw = raw.get("res", raw)  # wrapped and bare forms, as in E-B6-01/convert_to_omnidocbench.py
    blocks = []
    for k, b in enumerate(raw.get("parsing_res_list") or []):
        bb = b.get("block_bbox")
        if bb is None or len(bb) != 4:
            continue
        blocks.append({"rank": k, "bbox": [float(v) for v in bb], "label": b.get("block_label"),
                       "block_order": b.get("block_order")})
    return blocks


def match(items, blocks, thr):
    cand = []
    for i, it in enumerate(items):
        for j, bl in enumerate(blocks):
            v = iou(it["bbox"], bl["bbox"])
            if v >= thr:
                cand.append((v, i, j))
    cand.sort(key=lambda t: (-t[0], t[1], t[2]))
    used_i, used_j, pairs = set(), set(), {}
    for v, i, j in cand:
        if i in used_i or j in used_j:
            continue
        used_i.add(i)
        used_j.add(j)
        pairs[i] = j
    return pairs


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pages", required=True)
    p.add_argument("--raw-dir", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--iou", type=float, default=0.5)
    a = p.parse_args()
    n = missing = 0
    with open(a.out, "w", encoding="utf-8") as fo:
        for line in open(a.pages, encoding="utf-8"):
            pg = json.loads(line)
            key = hashlib.sha1(f"{pg['dataset']}/{pg['page_id']}".encode("utf-8")).hexdigest()
            d = os.path.join(a.raw_dir, key)
            if not os.path.isdir(d):
                continue  # not selected for PaddleOCR-VL (see pvl_infer.py --max-pages)
            blocks = load_blocks(d)
            if blocks is None:
                missing += 1
                fo.write(json.dumps({"page_id": pg["page_id"], "method": "paddleocr-vl",
                                     "skipped": "no_result_json"}) + "\n")
                continue
            items = pg["items"]
            pairs = match(items, blocks, a.iou)
            sub = [items[i] for i in sorted(pairs, key=lambda i: blocks[pairs[i]]["rank"])]
            subset = [it["id"] for it in sub]
            info = {"gt_items": len(items), "matched": len(subset), "pred_blocks": len(blocks)}
            fo.write(json.dumps({"page_id": pg["page_id"], "method": "paddleocr-vl", "order": subset,
                                 "subset": subset, "match": info}, ensure_ascii=False) + "\n")
            sub_in_input_order = [it for it in items if it["id"] in set(subset)]  # keep the shuffled order
            refs = ("naive", "columns") + (("naive-rtl", "columns-rtl") if pg.get("script") == "arabic" else ())
            for m in refs:
                fo.write(json.dumps({"page_id": pg["page_id"], "method": f"{m}@pvl-matched",
                                     "order": ro_rules.order(sub_in_input_order, m) if sub_in_input_order else [],
                                     "subset": subset}, ensure_ascii=False) + "\n")
            n += 1
    print(f"PaddleOCR-VL rows for {n} pages ({missing} without result JSON) -> {a.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
