#!/usr/bin/env python3
"""GriTS of TATR structure predictions against GloSAT cells, with the official TATR implementation.

Metric code: table-transformer src/grits.py (cells_to_relspan_grid, cells_to_grid, grits_top,
grits_loc), the implementation released with the GriTS paper (arXiv 2203.12555). Summary as in
src/eval.py compute_metrics_summary: mean over tables, also split into "simple" (no spanning cell in
the ground truth) and "complex".

Ground truth: prepared gt_tables/<style>_test.json (cells with row/column numbers re-derived from the
cell boxes by prepare_glosat.py; grid holes filled with flagged 1x1 placeholder cells).
GriTS_Con is NOT computed: GloSAT has no cell text (no TextEquiv in its Transkribus PAGE files and no
text in its ICDAR/VOC files), so it would compare empty strings.

Also writes one GloSAT-style ICDAR XML per page with the predicted cells (page coordinates, table
region = the ground-truth table box, end-row/end-col exclusive as in GloSAT dla/src/xml_utils.py),
so GloSAT's own eval_ICDAR_wF1.py and eval_rows_n_cols_only.py can score the same predictions.
"""
import argparse
import json
import multiprocessing
import os
import sys

SRC = None


def _init(src):
    global SRC
    SRC = src
    sys.path.insert(0, os.path.join(src, "src"))
    sys.path.insert(0, os.path.join(src, "detr"))


def _grid(cells, kind):
    import numpy as np
    import grits
    if not cells:
        return np.zeros((0, 0, 4)), 0
    g = grits.cells_to_relspan_grid(cells) if kind == "top" else grits.cells_to_grid(cells, key="bbox")
    holes = 0
    for row in g:
        for j, v in enumerate(row):
            if not isinstance(v, (list, tuple)):
                row[j] = [0, 0, 0, 0]  # slot covered by no cell: zero reward against anything
                holes += 1
    return np.array(g, dtype=float), holes


def score_one(args):
    true_cells, pred_cells = args
    import grits
    t_top, _ = _grid(true_cells, "top")
    t_loc, _ = _grid(true_cells, "loc")
    p_top, holes = _grid(pred_cells, "top")
    p_loc, _ = _grid(pred_cells, "loc")
    m = {"pred_grid_holes": holes}
    if p_top.size == 0:
        m.update(grits_top=0.0, grits_precision_top=1.0, grits_recall_top=0.0,
                 grits_loc=0.0, grits_precision_loc=1.0, grits_recall_loc=0.0, empty_prediction=True)
        return m
    (m["grits_top"], m["grits_precision_top"], m["grits_recall_top"], m["grits_top_upper_bound"]) = grits.grits_top(t_top, p_top)
    (m["grits_loc"], m["grits_precision_loc"], m["grits_recall_loc"], m["grits_loc_upper_bound"]) = grits.grits_loc(t_loc, p_loc)
    m["empty_prediction"] = False
    return m


def summarize(rows):
    names = ["grits_top", "grits_precision_top", "grits_recall_top", "grits_loc", "grits_precision_loc", "grits_recall_loc"]
    out = {}
    for part, sel in (("simple", lambda r: r["num_spanning_cells"] == 0),
                      ("complex", lambda r: r["num_spanning_cells"] > 0), ("all", lambda r: True)):
        rs = [r for r in rows if sel(r)]
        out[part] = {"num_tables": len(rs)}
        for n in names:
            if rs:
                out[part][n] = round(sum(r[n] for r in rs) / len(rs), 4)
    return out


def write_icdar(path, stem, tables):
    from tatr_common import box_to_points
    parts = ['<document filename="%s.xml">' % stem]
    for ti, (tb, cells) in enumerate(tables):
        parts.append('<table id="Table_%d"><Coords points="%s" />' % (ti, box_to_points(tb)))
        for ci, c in enumerate(cells):
            r, k = c["row_nums"], c["column_nums"]
            parts.append('<cell id="TableCell_%d_%d" start-row="%d" end-row="%d" start-col="%d" end-col="%d">'
                         '<Coords points="%s" /></cell>' % (ti, ci, min(r), max(r) + 1, min(k), max(k) + 1,
                                                            box_to_points(c["bbox"])))
        parts.append("</table>")
    parts.append("</document>")
    with open(path, "w") as f:
        f.write("".join(parts))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--gt", required=True, help="gt_tables/<style>_test.json")
    ap.add_argument("--pred", required=True, help="predict_structure.py output")
    ap.add_argument("--out", required=True, help="metrics JSON")
    ap.add_argument("--per-table", default="")
    ap.add_argument("--icdar-out", default="")
    ap.add_argument("--pool", type=int, default=8)
    ap.add_argument("--method", default="")
    ap.add_argument("--style", default="")
    a = ap.parse_args()

    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from predict_structure import table_key

    gt = json.load(open(a.gt))
    pred = json.load(open(a.pred))
    pairs, meta, missing = [], [], 0
    for e in gt:
        k = table_key(e["page_id"], e["table_bbox"])
        if k not in pred:
            missing += 1
            continue
        tc = [{"bbox": c["bbox"], "row_nums": c["row_nums"], "column_nums": c["column_nums"]} for c in e["cells"]]
        pairs.append((tc, pred[k]["cells"]))
        meta.append({"table_id": e["table_id"], "page_id": e["page_id"], "key": k,
                     "num_spanning_cells": e["num_spanning_cells"], "n_rows": e["n_rows"], "n_cols": e["n_cols"],
                     "grid_coverage": e.get("grid_coverage", 1.0),
                     "gt_placeholders": sum(1 for c in e["cells"] if c.get("placeholder"))})
    if not pairs:
        sys.exit("no ground-truth table has a prediction: refusing to score")

    with multiprocessing.Pool(a.pool, initializer=_init, initargs=(a.src,)) as pool:
        res = pool.map(score_one, pairs, chunksize=1)
    rows = [dict(m, **r) for m, r in zip(meta, res)]
    summary = summarize(rows)
    metrics = {
        "method": a.method, "style": a.style, "split": "test", "unit": "fraction (0-1)",
        "scorer": "table-transformer src/grits.py grits_top / grits_loc, mean over tables (src/eval.py compute_metrics_summary)",
        "grits-top": summary["all"].get("grits_top"), "grits-loc": summary["all"].get("grits_loc"),
        "grits-con": None, "grits-con_note": "not computable: GloSAT has no cell text",
        "summary": summary,
        "summary_grid_coverage_ge_0.9": summarize([r for r in rows if r["grid_coverage"] >= 0.9]),
        "n_gt_tables": len(gt), "n_scored_tables": len(rows), "n_gt_tables_without_prediction": missing,
        "n_empty_predictions": sum(r["empty_prediction"] for r in rows),
        "n_pred_grid_holes": sum(r["pred_grid_holes"] for r in rows),
    }
    json.dump(metrics, open(a.out, "w"), indent=2)
    if a.per_table:
        with open(a.per_table, "w") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")
    if a.icdar_out:
        os.makedirs(a.icdar_out, exist_ok=True)
        by_page = {}
        for e in gt:
            k = table_key(e["page_id"], e["table_bbox"])
            if k in pred:
                by_page.setdefault(e["page_id"], []).append((e["table_bbox"], pred[k]["cells"]))
        for pid, tables in by_page.items():
            stem = pid.split("-", 1)[1]
            write_icdar(os.path.join(a.icdar_out, stem + ".xml"), stem, tables)
    print(json.dumps({k: metrics[k] for k in ("grits-top", "grits-loc", "n_scored_tables", "n_empty_predictions")}))


if __name__ == "__main__":
    main()
