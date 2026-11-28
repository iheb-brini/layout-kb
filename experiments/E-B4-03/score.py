#!/usr/bin/env python3
"""Score predicted orders against the GT pages with ro_metrics.py (standard library only).

    python3 -I score.py --pages pages.jsonl --preds rules.jsonl [lr.jsonl pvl.jsonl ...] \
        --out metrics_<dataset>.json [--per-page per_page.jsonl]

Prediction rows: {"page_id", "method", "order": [ids]} plus optional
  "subset":  GT ids the prediction covers (PaddleOCR-VL: GT regions matched to its own regions);
             the GT is then restricted to that subset (induced sub-order) before scoring;
  "match":   {"gt_items": n, "matched": m, "pred_blocks": k}  (PaddleOCR-VL bookkeeping);
  "skipped": reason   (page not run by that method; counted, not scored).
"""
import argparse
import json
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ro_metrics as M  # noqa: E402


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pages", required=True)
    p.add_argument("--preds", nargs="+", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--per-page", default=None)
    p.add_argument("--group-by", default="", help="comma list of page meta keys to also report by, e.g. handwritten")
    a = p.parse_args()

    pages = {}
    for line in open(a.pages, encoding="utf-8"):
        pg = json.loads(line)
        pages[pg["page_id"]] = pg
    gts = {}

    scores = defaultdict(list)          # method -> [page score or None]
    grouped = defaultdict(list)         # (method, key, value) -> [...]
    bad = defaultdict(int)
    skipped = defaultdict(lambda: defaultdict(int))
    match = defaultdict(lambda: defaultdict(int))
    pp = open(a.per_page, "w", encoding="utf-8") if a.per_page else None
    for f in a.preds:
        if not os.path.exists(f):
            print(f"WARNING: prediction file missing, skipped: {f}", file=sys.stderr)
            continue
        for line in open(f, encoding="utf-8"):
            r = json.loads(line)
            m = r["method"]
            pg = pages.get(r["page_id"])
            if pg is None:
                bad[m] += 1
                continue
            if r.get("skipped"):
                skipped[m][r["skipped"]] += 1
                continue
            if r["page_id"] not in gts:
                gts[r["page_id"]] = M.from_json(pg["gt"])
            gt = gts[r["page_id"]]
            if "subset" in r:
                gt = gt.restrict(r["subset"])
            for k, v in (r.get("match") or {}).items():
                match[m][k] += v
            try:
                s = M.score_page(gt, r["order"])
            except ValueError as e:
                bad[m] += 1
                print(f"WARNING: {m} {r['page_id']}: {e}", file=sys.stderr)
                continue
            scores[m].append(s)
            for key in filter(None, a.group_by.split(",")):
                grouped[(m, key, str(pg.get("meta", {}).get(key)))].append(s)
            if pp and s is not None:
                pp.write(json.dumps({"page_id": r["page_id"], "method": m,
                                     **{k: s[k] for k in ("n_items", "n_pairs", "kendall-tau",
                                                          "ro-edit-distance", "exact")}}) + "\n")
    if pp:
        pp.close()
    first = next(iter(pages.values()), {})
    out = {"dataset": first.get("dataset"), "quality": first.get("quality"), "level": first.get("level"),
           "pages_in_file": len(pages), "methods": {}}
    for m, s in sorted(scores.items()):
        agg = M.aggregate(s)
        agg["pred_rows_invalid"] = bad.get(m, 0)
        agg["pages_skipped"] = dict(skipped.get(m, {}))
        if m in match:
            mm = dict(match[m])
            mm["gt_match_rate"] = (mm.get("matched", 0) / mm["gt_items"]) if mm.get("gt_items") else None
            agg["match"] = mm
        out["methods"][m] = agg
    for m, sk in skipped.items():
        if m not in out["methods"]:
            out["methods"][m] = {"pages_scored": 0, "pages_skipped": dict(sk), "pred_rows_invalid": bad.get(m, 0)}
    if grouped:
        out["by_group"] = {f"{m}|{k}={v}": M.aggregate(s) for (m, k, v), s in sorted(grouped.items())}
    json.dump(out, open(a.out, "w"), indent=2)
    for m, agg in out["methods"].items():
        print(f"{out['dataset']:10s} {m:28s} pages={agg.get('pages_scored')} "
              f"tau={agg.get('kendall-tau')} ned={agg.get('ro-edit-distance')} exact={agg.get('exact-order-rate')}")


if __name__ == "__main__":
    main()
