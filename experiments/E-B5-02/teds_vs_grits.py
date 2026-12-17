"""E-B5-02: TEDS and TEDS-Struct per table on the E-B5-01 structure predictions, and their agreement with GriTS.

Input: the structure-part-*.jsonl files E-B5-01 wrote (tatr_hooks.eval_tsr_sample_saving): for every scored
table the ground-truth cells and the predicted cells exactly as src/eval.py builds them (cell text slotted
from the PubTables-1M table words, the same text GriTS_Con sees), plus TATR's per-table GriTS metrics.

TEDS: reference implementation, ibm-aur-nlp/PubTabNet src/metric.py (class TEDS), imported unchanged.
HTML: cells_to_html below (PubTabNet layout: <thead> for column-header rows, <tbody> for the rest, every cell a
<td> with colspan/rowspan, cell text HTML-escaped); the same function for GT and prediction.

Usage: python teds_vs_grits.py --parts DIR --pubtabnet-src SRC --out DIR [--pool 8] [--subset N --seed 0]
"""
import argparse
import glob
import html as htmllib
import json
import math
import multiprocessing
import os
import random
import sys
import time

import numpy as np

TEDS_FULL = TEDS_STRUCT = None


def cells_to_html(cells):
    """TATR cells (row_nums, column_nums, header, cell_text) -> PubTabNet-style HTML string."""
    if not cells:
        return ""
    header_rows = set()
    for c in cells:
        if c["header"]:
            header_rows.update(c["row_nums"])
    rows = {}
    for c in cells:
        rows.setdefault(min(c["row_nums"]), []).append(c)
    n_rows = max(max(c["row_nums"]) for c in cells) + 1
    head, body = [], []
    for r in range(n_rows):
        tds = []
        for c in sorted(rows.get(r, []), key=lambda k: min(k["column_nums"])):
            attr = ""
            if len(c["column_nums"]) > 1:
                attr += f' colspan="{len(c["column_nums"])}"'
            if len(c["row_nums"]) > 1:
                attr += f' rowspan="{len(c["row_nums"])}"'
            tds.append(f"<td{attr}>{htmllib.escape(c.get('cell_text') or '', quote=False)}</td>")
        (head if r in header_rows else body).append("<tr>" + "".join(tds) + "</tr>")
    out = "<html><body><table>"
    if head:
        out += "<thead>" + "".join(head) + "</thead>"
    if body:
        out += "<tbody>" + "".join(body) + "</tbody>"
    return out + "</table></body></html>"


def grid_shape(cells):
    if not cells:
        return 0, 0
    return (max(max(c["row_nums"]) for c in cells) + 1, max(max(c["column_nums"]) for c in cells) + 1)


def header_rows(cells):
    return sorted({r for c in cells if c["header"] for r in c["row_nums"]})


def _init(src):
    global TEDS_FULL, TEDS_STRUCT
    sys.path.insert(0, src)
    from metric import TEDS  # PubTabNet src/metric.py
    TEDS_FULL = TEDS(structure_only=False, n_jobs=1)
    TEDS_STRUCT = TEDS(structure_only=True, n_jobs=1)


def _score(rec):
    t0 = time.time()
    gt = cells_to_html(rec["true_cells"])
    pr = cells_to_html(rec["pred_cells"])
    teds = TEDS_FULL.evaluate(pr, gt)
    teds_s = TEDS_STRUCT.evaluate(pr, gt)
    m = rec["metrics"]
    gr, gc = grid_shape(rec["true_cells"])
    pr_r, pr_c = grid_shape(rec["pred_cells"])
    return {"id": rec["id"], "teds": teds, "teds_struct": teds_s,
            "grits_top": m["grits_top"], "grits_con": m["grits_con"], "grits_loc": m["grits_loc"],
            "acc_con": m["acc_con"], "dar_con_original": rec.get("extra_metrics", {}).get("dar_con_original"),
            "num_spanning_cells": m["num_spanning_cells"], "gt_rows": gr, "gt_cols": gc,
            "pred_rows": pr_r, "pred_cols": pr_c, "gt_cells": len(rec["true_cells"]),
            "pred_cells": len(rec["pred_cells"]), "gt_header_rows": len(header_rows(rec["true_cells"])),
            "pred_header_rows": len(header_rows(rec["pred_cells"])), "secs": time.time() - t0}


def read_parts(d):
    for p in sorted(glob.glob(os.path.join(d, "structure-part-*.jsonl"))):
        with open(p) as f:
            for line in f:
                yield json.loads(line)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parts", required=True)
    ap.add_argument("--pubtabnet-src", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--pool", type=int, default=8)
    ap.add_argument("--subset", type=int, default=0)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    t0 = time.time()
    recs = list(read_parts(a.parts))
    recs.sort(key=lambda r: r["id"])
    assert len({r["id"] for r in recs}) == len(recs)
    print(f"loaded {len(recs)} tables in {time.time() - t0:.0f} s", flush=True)
    if a.subset and a.subset < len(recs):
        recs = random.Random(a.seed).sample(recs, a.subset)
        print(f"random subset {len(recs)} (random.Random({a.seed}).sample over tables sorted by id)", flush=True)
    t1 = time.time()
    rows = []
    with multiprocessing.get_context("fork").Pool(a.pool, initializer=_init, initargs=(a.pubtabnet_src,)) as pool:
        for i, r in enumerate(pool.imap_unordered(_score, recs, chunksize=4), 1):
            rows.append(r)
            if i % 2000 == 0 or i == len(recs):
                el = time.time() - t1
                print(f"TEDS {i}/{len(recs)} {el:.0f} s eta {el / i * (len(recs) - i):.0f} s", flush=True)
    rows.sort(key=lambda r: r["id"])
    with open(os.path.join(a.out, "per_table.jsonl"), "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
    print(f"TEDS wall {time.time() - t1:.0f} s, sum of per-table seconds {sum(r['secs'] for r in rows):.0f}")


if __name__ == "__main__":
    main()
