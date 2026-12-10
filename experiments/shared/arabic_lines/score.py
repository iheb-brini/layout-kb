#!/usr/bin/env python3
"""Score text-line predictions (PAGE XML) against the shared GT.

    python score.py --gt-dir D/gt --pred-dir P --split-file D/splits.json --out metrics.json [--pages test]

Predictions: PAGE XML named <page_id>.xml (any PAGE namespace), TextLine Coords and/or Baseline.
A missing prediction file counts as a page with no lines.

Metrics (README.md "Metrics" has the definitions and their sources):
  cBAD baseline P / R / F   Transkribus BaseLineEvaluationScheme v0.1.3 (E-B3-02's jar, Java and
                            cbad_eval.py txt writer), dynamic tolerance; F from page-averaged P and R.
  line IoU (LIU)            FEST definition (cards/metrics/line-iou.md): pred/GT pair matches if both
                            pixel precision and recall > 0.75; TP / (TP + FP + FN).
  DR / RA / FM              MatchScore = |G ∩ R| / |G ∪ R| >= 0.75 one-to-one (cards/metrics/line-f-measure.md).
  pixel IU                  union of line polygons as masks; TP / (TP + FP + FN) over pixels.
  merges / splits           pred line covering >= 50% of each of >= 2 GT lines (merge); GT line holding
                            >= 50% of each of >= 2 pred lines (split).
Aggregates: overall, blla_trained == false, and per difficulty tag x bucket (difficulty.json).
Polygon metrics are skipped on GT pages whose polygons were derived (BADAM). Baselines derived from
predicted polygons are counted and flagged in metrics.json.
Needs numpy and Pillow; Java for cBAD (or --no-cbad).
"""
import argparse
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import alines as A  # noqa: E402

KB = HERE.parent.parent.parent
CBAD_EVAL = Path(os.environ.get("CBAD_EVAL", KB / "experiments" / "E-B3-02" / "cbad_eval.py"))
JAR_REL = ("_envs/kraken/tools/TranskribusBaseLineEvaluationScheme_v0.1.3/"
           "TranskribusBaseLineEvaluationScheme-0.1.3-jar-with-dependencies.jar")
MATCH_T = 0.75   # FEST threshold for LIU (precision and recall) and MatchScore
COVER_T = 0.5    # merge/split coverage

SLUGS = {"P": "metric/cbad-baseline-p", "R": "metric/cbad-baseline-r", "F": "metric/cbad-baseline-f",
         "LIU": "metric/line-iou", "DR": "metric/detection-rate", "RA": "metric/recognition-accuracy",
         "FM": "metric/line-f-measure", "PIU": "metric/pixel-iou"}


def load_cbad_eval():
    spec = importlib.util.spec_from_file_location("cbad_eval", CBAD_EVAL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ------------------------------------------------------------------ prediction lines
def pred_lines(path, page_height):
    """Lines of a prediction file; derive the missing half of polygon/baseline and count it."""
    if not Path(path).is_file():
        return [], {"missing": True, "baselines_derived": 0, "polygons_derived": 0, "lines": 0}
    pg = A.read_page(path)
    bls = [l["baseline"] for l in pg["lines"] if len(l["baseline"]) >= 2]
    spacing = A.page_line_spacing(bls, page_height)
    out, nb, npd = [], 0, 0
    for l in pg["lines"]:
        poly, bl = l["polygon"], l["baseline"]
        npd += "polygon" in A.derived_fields(l["custom"])   # marked by the producer (E-B3-06 kraken adapter)
        if len(poly) < 3 and len(bl) >= 2:
            poly = A.polygon_from_baseline(bl, spacing)
            npd += 1
        if len(poly) < 3:
            continue
        if len(bl) < 2:
            bl = A.baseline_from_polygon(poly)
            nb += 1
        out.append({"polygon": poly, "baseline": bl})
    return out, {"missing": False, "baselines_derived": nb, "polygons_derived": npd, "lines": len(out)}


# ------------------------------------------------------------------ polygon metrics
def polygon_page_metrics(gt, pr, width, height):
    """Counts for one page. gt, pr: lists of polygons."""
    gm = [A.LineMask(p) for p in gt]
    pm = [A.LineMask(p) for p in pr]
    n1, n2 = len(gm), len(pm)
    inter = np.zeros((n2, n1), dtype=np.int64)
    if n1 and n2:
        gb = np.array([m.box for m in gm])
        for i, m in enumerate(pm):
            x0, y0, x1, y1 = m.box
            cand = np.nonzero((gb[:, 0] < x1) & (gb[:, 2] > x0) & (gb[:, 1] < y1) & (gb[:, 3] > y0))[0]
            for j in cand:
                inter[i, j] = A.intersection(m, gm[j])
    ga = np.array([m.area for m in gm], dtype=np.int64)
    pa = np.array([m.area for m in pm], dtype=np.int64)
    with np.errstate(divide="ignore", invalid="ignore"):
        prec = np.where(pa[:, None] > 0, inter / np.maximum(pa[:, None], 1), 0.0)
        rec = np.where(ga[None, :] > 0, inter / np.maximum(ga[None, :], 1), 0.0)
        union = pa[:, None] + ga[None, :] - inter
        iou = np.where(union > 0, inter / np.maximum(union, 1), 0.0)
    # LIU: both pixel precision and recall exceed 0.75; one-to-one, greedy by IoU
    tp_liu = _greedy(iou, (prec > MATCH_T) & (rec > MATCH_T))
    # MatchScore >= 0.75 (IoU > 0.5 already makes pairs unique; greedy kept for safety)
    m_fm = _greedy(iou, iou >= MATCH_T)
    merges = merged_gt = splits = 0
    if n1 and n2:
        cov_g = (inter >= COVER_T * ga[None, :]) & (ga[None, :] > 0)   # pred i holds >= 50% of GT j
        merges = int((cov_g.sum(1) >= 2).sum())
        merged_gt = int(cov_g[cov_g.sum(1) >= 2].any(0).sum())
        cov_p = (inter >= COVER_T * pa[:, None]) & (pa[:, None] > 0)   # >= 50% of pred i lies in GT j
        splits = int((cov_p.sum(0) >= 2).sum())
    gmask = A.page_mask(gm, width, height)
    pmask = A.page_mask(pm, width, height)
    ptp = int(np.logical_and(gmask, pmask).sum())
    pfp = int(pmask.sum()) - ptp
    pfn = int(gmask.sum()) - ptp
    return {"n_gt": n1, "n_pred": n2, "liu_tp": tp_liu, "liu_fp": n2 - tp_liu, "liu_fn": n1 - tp_liu,
            "fm_matches": m_fm, "merges": merges, "merged_gt_lines": merged_gt, "splits": splits,
            "pix_tp": ptp, "pix_fp": pfp, "pix_fn": pfn}


def _greedy(score, ok):
    idx = np.argwhere(ok)
    if len(idx) == 0:
        return 0
    order = np.argsort(-score[ok], kind="stable")
    used_p, used_g, n = set(), set(), 0
    for k in order:
        i, j = idx[k]
        if i in used_p or j in used_g:
            continue
        used_p.add(i); used_g.add(j); n += 1
    return n


def ratios(c):
    """Per-page (or pooled) ratios from counts."""
    d = c["liu_tp"] + c["liu_fp"] + c["liu_fn"]
    dr = c["fm_matches"] / c["n_gt"] if c["n_gt"] else None
    ra = c["fm_matches"] / c["n_pred"] if c["n_pred"] else (0.0 if c["n_gt"] else None)
    fm = (2 * dr * ra / (dr + ra)) if dr is not None and ra is not None and (dr + ra) > 0 else (0.0 if dr is not None else None)
    pd = c["pix_tp"] + c["pix_fp"] + c["pix_fn"]
    return {"LIU": c["liu_tp"] / d if d else None, "DR": dr, "RA": ra, "FM": fm,
            "PIU": c["pix_tp"] / pd if pd else None}


# ------------------------------------------------------------------ cBAD
# Per-page rows of Metric_BL_run.java (commit 7a2c86a, lines 270-276): "P, R, F, truth, hypo", or for a
# page that failed to load "      X            X           X  , truth, hypo" (no commas between the X).
PAGE_ROW = re.compile(r"^\s*(?:([0-9.]+|NaN)\s*,\s*([0-9.]+|NaN)\s*,\s*([0-9.]+|NaN)|(X)\s+X\s+X)\s*,\s*(.+?)\s*,\s*(.+?)\s*$")


def run_cbad(ids, gt_bl, pr_bl, work, java, jar):
    ce = load_cbad_eval()
    work.mkdir(parents=True, exist_ok=True)
    (work / "gt").mkdir(exist_ok=True)
    (work / "pred").mkdir(exist_ok=True)
    with open(work / "truth.lst", "w") as t, open(work / "reco.lst", "w") as r:
        for pid in ids:
            g, p = work / "gt" / f"{pid}.txt", work / "pred" / f"{pid}.txt"
            ce.write_txt(g, [[(int(round(x)), int(round(y))) for x, y in b] for b in gt_bl[pid]])
            ce.write_txt(p, [[(int(round(x)), int(round(y))) for x, y in b] for b in pr_bl[pid]])
            t.write(str(g.resolve()) + "\n")
            r.write(str(p.resolve()) + "\n")
    # E-B3-02 run.sh: java -Xmx8g -Djava.awt.headless=true -jar <jar> truth.lst reco.lst -no_s
    cmd = [java, "-Xmx8g", "-Djava.awt.headless=true", "-jar", jar, "truth.lst", "reco.lst", "-no_s"]
    res = subprocess.run(cmd, cwd=work, capture_output=True, text=True)
    (work / "eval.txt").write_text(res.stdout + "\n" + res.stderr)
    (work / "command.txt").write_text(" ".join(cmd) + "\n")
    per = {}
    back = {str((work / "pred" / f"{pid}.txt").resolve()): pid for pid in ids}
    for line in res.stdout.splitlines():
        m = PAGE_ROW.match(line)
        if not m or m.group(6) not in back:
            continue
        pid = back[m.group(6)]
        if m.group(4) == "X":
            per[pid] = {"P": None, "R": None, "F": None, "load_error": True}
        else:
            val = [None if g == "NaN" else float(g) for g in m.group(1, 2, 3)]
            per[pid] = {"P": val[0], "R": val[1], "F": val[2]}
    tot = {}
    for key, pat in (("P", r"Avg \(over pages\) P value:\s*([0-9.]+)"), ("R", r"Avg \(over pages\) R value:\s*([0-9.]+)"),
                     ("F", r"Resulting F_1 value:\s*([0-9.]+)")):
        mm = re.search(pat, res.stdout)
        tot[key] = float(mm.group(1)) if mm else None
    return per, tot, res.returncode, " ".join(cmd)


# ------------------------------------------------------------------ aggregation
def aggregate(rows):
    """rows: per-page dicts. cBAD: mean P, mean R over pages with a value, F from them (tool rule).
    Polygon metrics: pooled counts (primary) and mean of per-page values (macro)."""
    out = {"pages": len(rows)}
    cb = [r["cbad"] for r in rows if r.get("cbad") and r["cbad"].get("P") is not None]
    if cb:
        P = float(np.mean([c["P"] for c in cb]))
        R = float(np.mean([c["R"] for c in cb]))
        out.update({SLUGS["P"]: P, SLUGS["R"]: R, SLUGS["F"]: (2 * P * R / (P + R)) if P + R > 0 else 0.0,
                    "cbad_pages": len(cb)})
    else:
        out.update({SLUGS["P"]: None, SLUGS["R"]: None, SLUGS["F"]: None, "cbad_pages": 0})
    pr = [r["poly"] for r in rows if r.get("poly")]
    out["polygon_pages"] = len(pr)
    if pr:
        keys = ("n_gt", "n_pred", "liu_tp", "liu_fp", "liu_fn", "fm_matches", "merges", "merged_gt_lines",
                "splits", "pix_tp", "pix_fp", "pix_fn")
        pooled = {k: int(sum(p[k] for p in pr)) for k in keys}
        rat = ratios(pooled)
        for k in ("LIU", "DR", "RA", "FM", "PIU"):
            out[SLUGS[k]] = rat[k]
            vals = [ratios(p)[k] for p in pr]
            vals = [v for v in vals if v is not None]
            out[SLUGS[k] + "@page_mean"] = float(np.mean(vals)) if vals else None
        out["counts"] = pooled
        out["merges_per_100_gt_lines"] = 100.0 * pooled["merges"] / pooled["n_gt"] if pooled["n_gt"] else None
        out["splits_per_100_gt_lines"] = 100.0 * pooled["splits"] / pooled["n_gt"] if pooled["n_gt"] else None
    else:
        for k in ("LIU", "DR", "RA", "FM", "PIU"):
            out[SLUGS[k]] = None
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--gt-dir", required=True)
    ap.add_argument("--pred-dir", required=True)
    ap.add_argument("--split-file", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--pages", default="test", help="key of splits.json: test | val | fewshot_pool")
    ap.add_argument("--limit", type=int, default=0, help="score only the first N ids (sorted) of the split")
    ap.add_argument("--exclude", default="", help="file with page ids to leave out (e.g. few-shot training pages)")
    ap.add_argument("--difficulty", help="default: difficulty.json next to the split file")
    ap.add_argument("--data-root", default=os.environ.get("DATA_ROOT", ""))
    ap.add_argument("--java", help="default: $DATA_ROOT/_envs/kraken/java_path.txt (E-B3-02)")
    ap.add_argument("--cbad-jar", help=f"default: $DATA_ROOT/{JAR_REL}")
    ap.add_argument("--no-cbad", action="store_true")
    ap.add_argument("--work", help="folder for evaluator inputs/outputs (default: <out>.cbad/)")
    ap.add_argument("--label", default="", help="free text stored in metrics.json (method, dataset)")
    a = ap.parse_args()

    splits = json.loads(Path(a.split_file).read_text())
    if a.pages not in splits or not isinstance(splits[a.pages], list):
        sys.exit(f"--pages {a.pages}: not a list in {a.split_file}")
    ids = sorted(splits[a.pages])
    if a.exclude:
        ex = {l.strip() for l in Path(a.exclude).read_text().splitlines() if l.strip()}
        ids = [i for i in ids if i not in ex]
    if a.limit:
        ids = ids[:a.limit]
    dpath = Path(a.difficulty) if a.difficulty else Path(a.split_file).with_name("difficulty.json")
    diff = json.loads(dpath.read_text()) if dpath.is_file() else {}
    summ_path = Path(a.split_file).with_name("prep_summary.json")
    prep = json.loads(summ_path.read_text()) if summ_path.is_file() else {}

    rows, gt_bl, pr_bl = {}, {}, {}
    flags = defaultdict(int)
    for pid in ids:
        g = A.read_page(Path(a.gt_dir) / f"{pid}.xml")
        gl = g["lines"]
        gt_poly_derived = any("polygon" in A.derived_fields(l["custom"]) for l in gl)
        gt_bl_derived = sum("baseline" in A.derived_fields(l["custom"]) for l in gl)
        pl, info = pred_lines(Path(a.pred_dir) / f"{pid}.xml", g["height"])
        flags["pages"] += 1
        flags["pred_missing_pages"] += info["missing"]
        flags["pred_lines"] += info["lines"]
        flags["pred_baselines_derived"] += info["baselines_derived"]
        flags["pred_polygons_derived"] += info["polygons_derived"]
        flags["gt_lines"] += len(gl)
        flags["gt_baselines_derived"] += gt_bl_derived
        flags["gt_pages_polygons_derived"] += gt_poly_derived
        row = {"n_gt": len(gl), "n_pred": len(pl), "pred_missing": info["missing"],
               "pred_baselines_derived": info["baselines_derived"], "gt_baselines_derived": gt_bl_derived,
               "gt_polygons_derived": gt_poly_derived}
        if not gt_poly_derived:
            row["poly"] = polygon_page_metrics([l["polygon"] for l in gl], [l["polygon"] for l in pl],
                                               g["width"], g["height"])
            row.update({SLUGS[k]: v for k, v in ratios(row["poly"]).items()})
        gt_bl[pid] = [l["baseline"] for l in gl if len(l["baseline"]) >= 2]
        pr_bl[pid] = [l["baseline"] for l in pl if len(l["baseline"]) >= 2]
        rows[pid] = row

    cbad_meta = {"status": "skipped (--no-cbad)"}
    if not a.no_cbad:
        java = a.java or (Path(a.data_root, "_envs/kraken/java_path.txt").read_text().strip()
                          if a.data_root and Path(a.data_root, "_envs/kraken/java_path.txt").is_file() else "java")
        jar = a.cbad_jar or (str(Path(a.data_root, JAR_REL)) if a.data_root else "")
        if not jar or not Path(jar).is_file():
            sys.exit(f"cBAD evaluator jar not found ({jar!r}); run experiments/E-B3-02/setup.sh or pass --no-cbad")
        work = Path(a.work) if a.work else Path(str(a.out) + ".cbad")
        per, tot, rc, cmd = run_cbad(ids, gt_bl, pr_bl, work, java, jar)
        for pid in ids:
            rows[pid]["cbad"] = per.get(pid, {"P": None, "R": None, "F": None, "not_in_output": True})
            for k in ("P", "R", "F"):
                rows[pid][SLUGS[k]] = rows[pid]["cbad"].get(k)
        cbad_meta = {"status": "ok" if rc == 0 and tot.get("F") is not None else f"evaluator exit {rc}",
                     "tool_totals_all_pages": tot, "pages_with_value": sum(1 for p in per.values() if p.get("P") is not None),
                     "work_dir": str(work), "command": cmd}

    groups = {"overall": list(ids),
              "blla_trained_false": [i for i in ids if not diff.get(i, {}).get("blla_trained", False)]}
    by_bucket = {}
    for tag in A.TAGS:
        by_bucket[tag] = {}
        for b in ("low", "mid", "high", "na"):
            sel = [i for i in ids if diff.get(i, {}).get("bucket", {}).get(tag) == b]
            if sel:
                by_bucket[tag][b] = aggregate([rows[i] for i in sel])
    total_pred = max(1, flags["pred_lines"])
    out = {
        "label": a.label, "pages_key": a.pages, "limit": a.limit, "page_ids": len(ids),
        "gt_dir": str(Path(a.gt_dir).resolve()), "pred_dir": str(Path(a.pred_dir).resolve()),
        "split_file": str(Path(a.split_file).resolve()),
        "dataset": prep.get("dataset"), "gt_polygons": prep.get("gt_polygons"), "gt_baselines": prep.get("gt_baselines"),
        "unit": "fraction",
        "definitions": {
            "cbad": "Transkribus BaseLineEvaluationScheme v0.1.3, dynamic tolerance, P and R averaged over pages, "
                    "F from averaged P and R (E-B3-02 README 'Evaluation'); bucket rows re-average the tool's per-page P, R",
            "line_iou": "cards/metrics/line-iou.md (FEST, arXiv 2509.12965v1 Sec. 4): match if pixel precision and recall > 0.75, "
                        "one-to-one greedy by IoU; TP/(TP+FP+FN); line = filled GT/pred polygon",
            "dr_ra_fm": "cards/metrics/line-f-measure.md (FEST Eqs. 2-3): MatchScore = IoU of pixel sets >= 0.75; "
                        "DR = M/N1, RA = M/N2, FM = 2 DR RA / (DR + RA)",
            "pixel_iu": "union of filled line polygons; TP/(TP+FP+FN) over pixels (cards/metrics/line-iou.md companion PIU)",
            "merge": "pred line with |pred ∩ gt| >= 0.5 |gt| for >= 2 GT lines; merged_gt_lines = GT lines involved",
            "split": "GT line with |pred ∩ gt| >= 0.5 |pred| for >= 2 pred lines",
            "aggregation": "polygon metrics pooled over pages (primary; '@page_mean' = mean of per-page values); "
                           "FEST does not state its aggregation (cards)",
        },
        "flags": {
            **dict(flags),
            "pred_baselines_derived_share": flags["pred_baselines_derived"] / total_pred,
            "cbad_uses_derived_pred_baselines": flags["pred_baselines_derived"] > 0,
            "cbad_uses_derived_gt_baselines": flags["gt_baselines_derived"] > 0,
            "polygon_metrics_skipped_pages_gt_polygons_derived": flags["gt_pages_polygons_derived"],
            "baseline_rule": A.RULES["baseline_from_polygon"], "polygon_rule": A.RULES["polygon_from_baseline"],
        },
        "cbad_evaluator": cbad_meta,
        "aggregate": {k: aggregate([rows[i] for i in v]) for k, v in groups.items()},
        "by_bucket": by_bucket,
        "thresholds": {k: list(v) for k, v in A.THRESHOLDS.items()},
        "per_page": {pid: {k: v for k, v in r.items()} for pid, r in rows.items()},
    }
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(out, indent=1, default=lambda o: int(o) if isinstance(o, np.integer) else float(o)))
    o = out["aggregate"]["overall"]
    print(json.dumps({"pages": o["pages"], "cbad_F": o[SLUGS["F"]], "LIU": o[SLUGS["LIU"]], "FM": o[SLUGS["FM"]],
                      "PIU": o[SLUGS["PIU"]], "pred_baselines_derived_share": out["flags"]["pred_baselines_derived_share"]}))


if __name__ == "__main__":
    main()
