#!/usr/bin/env python3
"""E-B3-04: collect pixel-level and object-level scores of the same predictions, rank the methods under
each view, and compare the rankings.

    python3 compare.py --kb <repo> --work <work dir> --run-dir <runs/2026...-pixel-vs-object-metrics>

Inputs (all made by run.sh):
  <work>/diva_regions.csv                 diva_regions.py output (per run x page x class counts)
  <work>/diva_lines/score/<run>__<variant>.json   shared score.py output on E-B7-04 kraken lines
  <work>/bcov/<name>.json                 baseline_cov.py output (per page counts)
  <kb>/runs/20261129-experimenter-e-b7-04-*/metrics.json   official DIVA mean IU (reused)
  <kb>/runs/2026121?-experimenter-{kraken-ft,unet,unetpp-cc}-<ds>-k?-s?/eval/score.json  (reused)
  <kb>/runs/20261211-experimenter-<m>-<ds>-zeroshot/metrics.json                       (reused)
Outputs in --run-dir: scores_long.csv, per_method.csv, rank_comparison.csv, swaps.csv, metrics.json,
table.md (the summary tables; notes.md is written by hand from them).
"""
import argparse
import csv
import itertools
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "shared" / "arabic_lines"))
import score as S  # noqa: E402

EB307_DATASETS = ["badam", "muharaf", "arams", "vml-ahte"]
ZERO_SHOT = ["docufcn", "kraken", "paddle", "paddle-quad", "surya"]     # E-B3-06; oracle (GT-derived) left out
TOL = 0.25


def f1(p, r):
    return 2 * p * r / (p + r) if p is not None and r is not None and p + r > 0 else (0.0 if p is not None and r is not None else None)


def nz(x):
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else x


# ----------------------------------------------------------------------------- DIVA regions
def diva_region_scores(kb, work):
    rows = list(csv.DictReader(open(work / "diva_regions.csv")))
    bad = [r for r in rows if r["cls"].startswith("_")]
    agg = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    port_page = defaultdict(dict)
    for r in rows:
        if r["cls"].startswith("_"):
            continue
        a = agg[r["run"]][r["cls"]]
        for k in ("pix_tp", "pix_fp", "pix_fn", "n_gt", "n_pred", "tp50", "tp75", "merges", "merged_gt", "splits"):
            a[k] += int(r[k])
        port_page[r["run"]][r["page"]] = float(r["port_mean_iu_page"])
    out, checks = [], []
    for run, cls in sorted(agg.items()):
        m = re.match(r"\d+-experimenter-e-b7-04-(kraken|unet)-(cb55|csg18|csg863)-n(\d+|all)-s(\d)", run)
        method, ms, n, seed = m.groups()
        met = json.loads((kb / "runs" / run / "metrics.json").read_text())["regions"]["test"]
        off = met["official_mean_iu_avg_over_pages"]
        off_page = met.get("official_mean_iu_per_page") or json.loads(
            (kb / "runs" / run / "eval" / "regions_test.json").read_text())["summary"]["official_mean_iu_per_page"]
        diffs = [abs(port_page[run][p] - v) for p, v in off_page.items() if p in port_page[run]]
        checks.append({"run": run, "pages": len(diffs), "max_abs_port_minus_tool": max(diffs) if diffs else None})
        fg_iu, f50, f75, P50, R50 = [], [], [], [], []
        for c, a in cls.items():
            d = a["pix_tp"] + a["pix_fp"] + a["pix_fn"]
            if d:
                fg_iu.append(a["pix_tp"] / d)
            if a["n_gt"] or a["n_pred"]:
                p50 = a["tp50"] / a["n_pred"] if a["n_pred"] else 0.0
                r50 = a["tp50"] / a["n_gt"] if a["n_gt"] else 0.0
                p75 = a["tp75"] / a["n_pred"] if a["n_pred"] else 0.0
                r75 = a["tp75"] / a["n_gt"] if a["n_gt"] else 0.0
                f50.append(f1(p50, r50)); f75.append(f1(p75, r75)); P50.append(p50); R50.append(r50)
        ngt = sum(a["n_gt"] for a in cls.values())
        npr = sum(a["n_pred"] for a in cls.values())
        rec = {"dataset": f"diva-{ms}", "task": "regions", "family": "E-B7-04", "method": method,
               "config": f"{method}-n{n}", "seed": f"s{seed}", "run": run,
               "pix_official_mean_iu": off, "pix_fg_iou": float(np.mean(fg_iu)),
               "obj_region_f1@0.5": float(np.mean(f50)), "obj_region_f1@0.75": float(np.mean(f75)),
               "obj_region_p@0.5": float(np.mean(P50)), "obj_region_r@0.5": float(np.mean(R50)),
               "n_gt_obj": ngt, "n_pred_obj": npr, "pred_per_gt": npr / ngt if ngt else None,
               "merges_per_100_gt": 100 * sum(a["merges"] for a in cls.values()) / ngt if ngt else None,
               "splits_per_100_gt": 100 * sum(a["splits"] for a in cls.values()) / ngt if ngt else None}
        for c, a in cls.items():
            d = a["pix_tp"] + a["pix_fp"] + a["pix_fn"]
            rec[f"pix_iou_{c}"] = a["pix_tp"] / d if d else None
            rec[f"obj_f1@0.5_{c}"] = f1(a["tp50"] / a["n_pred"] if a["n_pred"] else 0.0,
                                         a["tp50"] / a["n_gt"] if a["n_gt"] else 0.0) if (a["n_gt"] or a["n_pred"]) else None
            rec[f"n_gt_{c}"], rec[f"n_pred_{c}"] = a["n_gt"], a["n_pred"]
        out.append(rec)
    return out, checks, bad


# ----------------------------------------------------------------------------- line scores (shared scorer)
def bcov_agg(rows, pages=None, tol=TOL):
    sel = [r for p, r in rows.items() if pages is None or p in pages]
    gp = sum(r["gt_pts"] for r in sel); pp = sum(r["pred_pts"] for r in sel)
    gc = sum(r[f"gt_cov@{tol}"] for r in sel); pc = sum(r[f"pred_cov@{tol}"] for r in sel)
    P = pc / pp if pp else 0.0
    R = gc / gp if gp else None
    return {"P": P, "R": R, "F": f1(P, R)}


def line_record(score_json, bcov_rows):
    """Pixel and object views from one score.py output (+ baseline coverage), on the same pages."""
    pp = score_json["per_page"]
    allp = list(pp)
    polyp = [p for p in allp if pp[p].get("poly")]
    rec = {"pages_all": len(allp), "pages_poly": len(polyp)}
    a_all = S.aggregate([pp[p] for p in allp])
    rec["obj_cbad_f_all"] = a_all[S.SLUGS["F"]]
    rec["obj_cbad_p_all"], rec["obj_cbad_r_all"] = a_all[S.SLUGS["P"]], a_all[S.SLUGS["R"]]
    if polyp:
        a = S.aggregate([pp[p] for p in polyp])
        rec.update({"pix_poly_iou": a[S.SLUGS["PIU"]], "obj_liu": a[S.SLUGS["LIU"]], "obj_fm": a[S.SLUGS["FM"]],
                    "obj_dr": a[S.SLUGS["DR"]], "obj_ra": a[S.SLUGS["RA"]],
                    "obj_cbad_f_poly": a[S.SLUGS["F"]],
                    "merges_per_100_gt": a["merges_per_100_gt_lines"], "splits_per_100_gt": a["splits_per_100_gt_lines"],
                    "pred_per_gt": a["counts"]["n_pred"] / a["counts"]["n_gt"] if a["counts"]["n_gt"] else None})
    else:
        ng = sum(pp[p]["n_gt"] for p in allp); npd = sum(pp[p]["n_pred"] for p in allp)
        rec.update({"pix_poly_iou": None, "obj_liu": None, "obj_fm": None, "obj_cbad_f_poly": None,
                    "pred_per_gt": npd / ng if ng else None})
    if bcov_rows is not None:
        missing = set(allp) - set(bcov_rows)
        if missing:
            raise SystemExit(f"baseline coverage lacks {len(missing)} pages")
        b = bcov_agg(bcov_rows, set(allp))
        rec.update({"pix_bl_cov_f_all": b["F"], "pix_bl_cov_p_all": b["P"], "pix_bl_cov_r_all": b["R"]})
        for t in (0.1, 0.5):
            rec[f"pix_bl_cov_f_all@{t}"] = bcov_agg(bcov_rows, set(allp), t)["F"]
        if polyp:
            rec["pix_bl_cov_f_poly"] = bcov_agg(bcov_rows, set(polyp))["F"]
    return rec


def diva_line_scores(kb, work):
    out = []
    for f in sorted((work / "diva_lines" / "score").glob("*__region.json")):
        run = f.name.split("__")[0]
        m = re.match(r"\d+-experimenter-e-b7-04-(kraken0|kraken)-(cb55|csg18|csg863)-n(\d+|all)-s(\d)", run)
        method, ms, n, seed = m.groups()
        sj = json.loads(f.read_text())
        bc = work / "bcov" / f"diva__{run}.json"
        rec = line_record(sj, json.loads(bc.read_text()) if bc.is_file() else None)
        prev = json.loads((kb / "runs" / run / "metrics.json").read_text())["lines"]
        rec.update({"dataset": f"diva-{ms}", "task": "lines", "family": "E-B7-04", "method": method,
                    "config": f"{method}-n{n}", "seed": f"s{seed}", "run": run,
                    "e_b7_04_cbad_f_region": ((prev.get("test") or {}).get("region_filtered") or {}).get("F")})
        out.append(rec)
    return out


def eb307_scores(kb, work):
    out = []
    for ds in EB307_DATASETS:
        for d in sorted(kb.glob(f"runs/2026121*-experimenter-*-{ds}-k?-s?")):
            m = re.match(rf"\d+-experimenter-(kraken-ft|unet|unetpp-cc)-{re.escape(ds)}-k(\d)-(s\d)$", d.name)
            if not m:
                continue
            method, k, seed = m.groups()
            sj = json.loads((d / "eval" / "score.json").read_text())
            job = f"{method}-{ds}-k{k}-{seed}"
            bc = work / "bcov" / f"eb307__{job}.json"
            rec = line_record(sj, json.loads(bc.read_text()) if bc.is_file() else None)
            rec.update({"dataset": ds, "task": "lines", "family": "E-B3-07", "method": method,
                        "config": f"{method}-k{k}", "seed": seed, "run": d.name})
            out.append(rec)
        for zm in ZERO_SHOT:
            d = kb / "runs" / f"20261211-experimenter-{zm}-{ds}-zeroshot"
            if not (d / "metrics.json").is_file():
                continue
            sj = json.loads((d / "metrics.json").read_text())
            bc = work / "bcov" / f"zs__{zm}-{ds}.json"
            rec = line_record(sj, json.loads(bc.read_text()) if bc.is_file() else None)
            rec.update({"dataset": ds, "task": "lines", "family": "E-B3-06", "method": f"zs-{zm}",
                        "config": f"zs-{zm}", "seed": "-", "run": d.name})
            out.append(rec)
    return out


# ----------------------------------------------------------------------------- rankings
def ranks(vals):
    """Rank 1 = best (highest); ties get the average rank."""
    return stats.rankdata([-v for v in vals], method="average")


def compare(items, pix, obj):
    """items: list of (name, pix value, obj value, extra dict)."""
    it = [x for x in items if x[1] is not None and x[2] is not None]
    n = len(it)
    if n < 3:
        return None, []
    pv = np.array([x[1] for x in it]); ov = np.array([x[2] for x in it])
    tau = stats.kendalltau(pv, ov)            # tau-b
    rho = stats.spearmanr(pv, ov)
    rp, ro = ranks(pv), ranks(ov)
    swaps = []
    pairs = 0
    for i, j in itertools.combinations(range(n), 2):
        dp, do = pv[i] - pv[j], ov[i] - ov[j]
        if dp == 0 or do == 0:
            continue
        pairs += 1
        if np.sign(dp) != np.sign(do):
            a, b = (i, j) if dp > 0 else (j, i)          # a preferred by the pixel view, b by the object view
            swaps.append({"pixel_prefers": it[a][0], "object_prefers": it[b][0],
                          "pix_a": pv[a], "pix_b": pv[b], "obj_a": ov[a], "obj_b": ov[b],
                          "pix_margin": abs(dp), "obj_margin": abs(do),
                          "a_extra": it[a][3], "b_extra": it[b][3]})
    best_p, best_o = it[int(np.argmax(pv))][0], it[int(np.argmax(ov))][0]
    res = {"n_items": n, "kendall_tau_b": float(tau.statistic), "kendall_p": float(tau.pvalue),
           "spearman_rho": float(rho.statistic), "spearman_p": float(rho.pvalue),
           "pairs": pairs, "discordant_pairs": len(swaps), "discordant_share": len(swaps) / pairs if pairs else None,
           "top1_pixel": best_p, "top1_object": best_o, "top1_agree": best_p == best_o,
           "rank_pixel": {it[i][0]: float(rp[i]) for i in range(n)},
           "rank_object": {it[i][0]: float(ro[i]) for i in range(n)},
           "max_rank_shift": float(np.max(np.abs(rp - ro)))}
    return res, swaps


def config_means(recs, keys):
    g = defaultdict(list)
    for r in recs:
        g[r["config"]].append(r)
    out = []
    for c, rs in g.items():
        m = {"config": c, "method": rs[0]["method"], "n_seeds": len(rs)}
        for k in keys:
            v = [r.get(k) for r in rs if r.get(k) is not None]
            m[k] = float(np.mean(v)) if len(v) == len(rs) else None
        out.append(m)
    return out


PAIRS = {
    ("diva", "regions"): [("pix_official_mean_iu", "obj_region_f1@0.5", "primary"),
                          ("pix_fg_iou", "obj_region_f1@0.5", "foreground only"),
                          ("pix_official_mean_iu", "obj_region_f1@0.75", "strict match")],
    ("diva", "lines"): [("pix_poly_iou", "obj_cbad_f_all", "primary: polygon pixels vs cBAD"),
                        ("pix_poly_iou", "obj_liu", "same geometry: polygons"),
                        ("pix_bl_cov_f_all", "obj_cbad_f_all", "same geometry: baselines")],
    ("eb307", "lines"): [("pix_poly_iou", "obj_cbad_f_poly", "primary: polygon pixels vs cBAD (polygon pages)"),
                         ("pix_poly_iou", "obj_liu", "same geometry: polygons"),
                         ("pix_bl_cov_f_all", "obj_cbad_f_all", "same geometry: baselines (all pages)")],
}
DIAG = ["merges_per_100_gt", "splits_per_100_gt", "pred_per_gt"]


def fmt(x, d=3):
    return "—" if x is None else (f"{x:.{d}f}" if isinstance(x, float) else str(x))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--kb", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--run-dir", required=True)
    a = ap.parse_args()
    kb, work, rd = Path(a.kb), Path(a.work), Path(a.run_dir)
    reg, checks, bad = diva_region_scores(kb, work)
    dl = diva_line_scores(kb, work)
    eb = eb307_scores(kb, work)
    allrecs = reg + dl + eb
    keys = sorted({k for r in allrecs for k in r})
    lead = ["dataset", "task", "family", "method", "config", "seed", "run"]
    with open(rd / "scores_long.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=lead + [k for k in keys if k not in lead])
        w.writeheader()
        for r in allrecs:
            w.writerow({k: (round(v, 6) if isinstance(v, float) else v) for k, v in r.items()})

    comparisons, swaps_out, per_method = [], [], []
    groups = defaultdict(list)
    for r in allrecs:
        groups[(r["dataset"], r["task"])].append(r)
    for (ds, task), recs in sorted(groups.items()):
        fam = "diva" if ds.startswith("diva") else "eb307"
        pairs = PAIRS[(fam, task)]
        mkeys = sorted({p for p, _, _ in pairs} | {o for _, o, _ in pairs} | set(DIAG))
        fs = [r for r in recs if r["family"] != "E-B3-06"]
        zs = [r for r in recs if r["family"] == "E-B3-06"]
        cm = config_means(fs, mkeys)
        zsm = config_means(zs, mkeys)
        for c in cm + zsm:
            per_method.append({"dataset": ds, "task": task, **{k: c.get(k) for k in ["config", "method", "n_seeds"] + mkeys}})
        sets = {"runs": [(r["config"] + "-" + r["seed"], r) for r in fs],
                "configs": [(c["config"], c) for c in cm]}
        if zs:
            sets["configs+zero-shot"] = [(c["config"], c) for c in cm + zsm]
        for set_name, its in sets.items():
            for pk, ok, label in pairs:
                items = [(n, r.get(pk), r.get(ok), {k: r.get(k) for k in DIAG}) for n, r in its]
                res, sw = compare(items, pk, ok)
                if res is None:
                    continue
                comparisons.append({"dataset": ds, "task": task, "item_set": set_name, "pixel_metric": pk,
                                    "object_metric": ok, "label": label, **res})
                for s in sw:
                    swaps_out.append({"dataset": ds, "task": task, "item_set": set_name, "pixel_metric": pk,
                                      "object_metric": ok, **{k: v for k, v in s.items() if not k.endswith("extra")},
                                      **{f"a_{k}": s["a_extra"].get(k) for k in DIAG},
                                      **{f"b_{k}": s["b_extra"].get(k) for k in DIAG}})

    with open(rd / "per_method.csv", "w", newline="") as f:
        ks = ["dataset", "task", "config", "method", "n_seeds"] + sorted({k for r in per_method for k in r} - {"dataset", "task", "config", "method", "n_seeds"})
        w = csv.DictWriter(f, fieldnames=ks)
        w.writeheader()
        for r in per_method:
            w.writerow({k: (round(v, 6) if isinstance(v, float) else v) for k, v in r.items()})
    with open(rd / "rank_comparison.csv", "w", newline="") as f:
        ks = ["dataset", "task", "item_set", "pixel_metric", "object_metric", "label", "n_items", "kendall_tau_b",
              "kendall_p", "spearman_rho", "spearman_p", "pairs", "discordant_pairs", "discordant_share",
              "top1_pixel", "top1_object", "top1_agree", "max_rank_shift"]
        w = csv.DictWriter(f, fieldnames=ks, extrasaction="ignore")
        w.writeheader()
        for r in comparisons:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
    with open(rd / "swaps.csv", "w", newline="") as f:
        ks = list(swaps_out[0]) if swaps_out else ["dataset"]
        w = csv.DictWriter(f, fieldnames=ks)
        w.writeheader()
        for r in swaps_out:
            w.writerow({k: (round(v, 5) if isinstance(v, float) else v) for k, v in r.items()})

    # swap diagnosis: in each discordant pair, does the pixel-preferred item split / merge more?
    diag = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for s in swaps_out:
        key = (s["dataset"], s["task"], s["item_set"], s["pixel_metric"], s["object_metric"])
        for k in DIAG:
            va, vb = s.get(f"a_{k}"), s.get(f"b_{k}")
            if va is None or vb is None or va == vb:
                continue
            diag[key][k][0] += va > vb
            diag[key][k][1] += 1
    diag_out = [{"dataset": k[0], "task": k[1], "item_set": k[2], "pixel_metric": k[3], "object_metric": k[4],
                 **{f"pixel_preferred_has_more_{m}": f"{v[0]}/{v[1]}" for m, v in d.items()}} for k, d in diag.items()]

    metrics = {"experiment": "E-B3-04", "kind": "rescoring", "comparisons": comparisons, "swap_diagnosis": diag_out,
               "diva_port_vs_tool_check": checks, "diva_region_rows_with_problems": bad,
               "n_records": len(allrecs)}
    (rd / "metrics.json").write_text(json.dumps(metrics, indent=1, default=float))

    # ---------------------------------------------------------------- table.md
    L = ["# E-B3-04 — pixel-level vs object-level rankings", "",
         "Kendall tau-b and Spearman rho between the method rankings under a pixel metric and an object metric, "
         "per dataset. `configs` = method x training size (few-shot seeds averaged), `runs` = every run, "
         "`configs+zero-shot` adds E-B3-06's zero-shot models (oracle left out). Discordant = pairs the two views "
         "order differently (ties skipped).", ""]
    L += ["## Rank agreement", "",
          "| dataset | task | items | pixel metric | object metric | n | tau-b | rho | discordant | top-1 pixel | top-1 object |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for c in comparisons:
        L.append(f"| {c['dataset']} | {c['task']} | {c['item_set']} | {c['pixel_metric']} | {c['object_metric']} | "
                 f"{c['n_items']} | {c['kendall_tau_b']:.3f} | {c['spearman_rho']:.3f} | "
                 f"{c['discordant_pairs']}/{c['pairs']} | {c['top1_pixel']} | {c['top1_object']} |")
    L += ["", "## Scores per configuration (mean over seeds)", ""]
    for (ds, task) in sorted({(r["dataset"], r["task"]) for r in per_method}):
        rows = [r for r in per_method if r["dataset"] == ds and r["task"] == task]
        fam = "diva" if ds.startswith("diva") else "eb307"
        cols = []
        for p, o, _ in PAIRS[(fam, task)]:
            for k in (p, o):
                if k not in cols:
                    cols.append(k)
        cols += DIAG
        L += [f"### {ds} — {task}", "", "| config | n | " + " | ".join(cols) + " |",
              "| --- | --- | " + " | ".join("---" for _ in cols) + " |"]
        prim = PAIRS[(fam, task)][0][0]
        for r in sorted(rows, key=lambda r: -(r.get(prim) if r.get(prim) is not None else -1)):
            L.append(f"| {r['config']} | {r['n_seeds']} | " + " | ".join(fmt(r.get(k)) for k in cols) + " |")
        L.append("")
    L += ["## Swap diagnosis", "",
          "For each discordant pair: is the item the pixel view prefers the one with more merges / splits / "
          "predicted objects per GT object? (count of pairs where yes / pairs where the two differ)", "",
          "| dataset | task | items | pixel | object | merges | splits | pred/GT |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for d in diag_out:
        L.append(f"| {d['dataset']} | {d['task']} | {d['item_set']} | {d['pixel_metric']} | {d['object_metric']} | "
                 f"{d.get('pixel_preferred_has_more_merges_per_100_gt', '—')} | "
                 f"{d.get('pixel_preferred_has_more_splits_per_100_gt', '—')} | {d.get('pixel_preferred_has_more_pred_per_gt', '—')} |")
    (rd / "table.md").write_text("\n".join(L) + "\n")
    print(f"{len(allrecs)} records, {len(comparisons)} comparisons, {len(swaps_out)} discordant pairs")


if __name__ == "__main__":
    main()
