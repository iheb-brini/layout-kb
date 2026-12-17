"""metrics.json, table.md and the per-page CSV for the E-B0-02 run folder. Numbers only.

    python summarize.py WORK_DIR RUN_DIR

WORK_DIR holds per-page.csv and gt-stats.json from score_prima.py and <setting>/<method>/<page>.json
from run_methods.py (for status, region counts, times and the frame filter's counts).
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np

import regionscore as S

METHODS = ["xycut", "rlsa", "docstrum", "voronoi", "whitespace"]
SETTINGS = ["raw", "noframe"]
VIEWS = ["text", "all"]
KEEP = ["page", "setting", "method", "view", "n_ref", "n_ref_scored", "n_pred", "n_pred_kept", "n_pred_ignored",
        "ref_fg", "pred_fg", "pix_tp_p", "pix_tp_r", "covered_ref_fg", "sum_best_iou", "tp_fg", "tp_area", "split_refs",
        "split_pieces", "merge_preds", "merged_refs", "side_merges", "missed_refs", "false_preds", "one_region"]


def main():
    work, run = Path(sys.argv[1]), Path(sys.argv[2])
    run.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader((work / "per-page.csv").open()))
    gt = json.loads((work / "gt-stats.json").read_text())
    pages = sorted({r["page"] for r in rows})
    M = {"pages": len(pages), "ground_truth": gt, "results": {}}
    # outputs: status, time, frame filter
    info = {}
    for s in SETTINGS:
        for m in METHODS:
            secs, fails, frames = [], [], 0
            for p in pages:
                js = work / s / m / f"{p}.json"
                if not js.exists():
                    fails.append(p)
                    continue
                d = json.loads(js.read_text())
                secs.append(d["seconds"])
                frames += d["preprocessing"].get("frames_removed", 0) > 0
            info[(s, m)] = {"pages_ok": len(secs), "pages_failed": len(fails), "failed": fails,
                            "seconds_median": round(float(np.median(secs)), 2) if secs else None,
                            "seconds_max": round(float(np.max(secs)), 1) if secs else None,
                            "seconds_total": round(float(np.sum(secs)), 0) if secs else None,
                            "pages_with_frames_removed": frames if s == "noframe" else 0}
    for s in SETTINGS:
        for m in METHODS:
            for v in VIEWS:
                rr = [r for r in rows if r["setting"] == s and r["method"] == m and r["view"] == v and r["status"] == "ok"]
                ag = S.aggregate(rr)
                npred = [int(r["n_pred"]) for r in rr]
                ag.update({"regions_median": float(np.median(npred)) if npred else None,
                           "regions_min": min(npred) if npred else None, "regions_max": max(npred) if npred else None,
                           **info[(s, m)]})
                M["results"][f"{s}/{m}/{v}"] = ag
    M["ranking_text_view"] = {s: {
        "by_obj_F1_fg": sorted(METHODS, key=lambda m: -M["results"][f"{s}/{m}/text"]["obj_F1_fg"]),
        "by_pix_F1": sorted(METHODS, key=lambda m: -M["results"][f"{s}/{m}/text"]["pix_F1"]),
        "by_mIoU": sorted(METHODS, key=lambda m: -M["results"][f"{s}/{m}/text"]["mIoU"])} for s in SETTINGS}
    # sensitivity: pages whose ground-truth regions hold under half of the page's ink (incomplete annotation)
    cov_f = work / "gt-ink-coverage.json"
    if cov_f.exists():
        cov = json.loads(cov_f.read_text())
        low = sorted(p for p, c in cov.items() if c < 0.5)
        M["gt_ink_coverage"] = {"median": float(np.median(list(cov.values()))), "p5": float(np.percentile(list(cov.values()), 5)),
                                "pages_below_0.5": {p: round(cov[p], 3) for p in low}}
        M["text_view_without_low_coverage_pages"] = {}
        for s in SETTINGS:
            for m in METHODS:
                ag = S.aggregate([r for r in rows if r["setting"] == s and r["method"] == m and r["view"] == "text"
                                  and r["status"] == "ok" and r["page"] not in low])
                M["text_view_without_low_coverage_pages"][f"{s}/{m}"] = {k: ag[k] for k in ("pages", "pix_F1", "mIoU", "obj_F1_fg", "false_pred_share")}
    (run / "metrics.json").write_text(json.dumps(M, indent=1))
    with (run / "per-page.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=KEEP, extrasaction="ignore")
        w.writeheader()
        w.writerows(r for r in rows if r["status"] == "ok")
    table(run, M)


def table(run, M):
    gt = M["ground_truth"]
    L = ["# E-B0-02 tables", "",
         f"PRImA Layout Analysis Dataset, {M['pages']} pages, {gt['region_tags']['TextRegion']} text regions "
         f"(median {gt['text_regions_per_page']['median']:.0f} per page). Region types: "
         + ", ".join(f"{k} {v}" for k, v in gt["region_tags"].items()) + ". Text region subtypes: "
         + ", ".join(f"{k} {v}" for k, v in gt["text_region_types"].items()) + ".", "",
         "All counts in foreground (ink) pixels of E-B0-01's Sauvola binarisation; definitions in `experiments/E-B0-02/README.md`. "
         "Pooled over pages (sums, then ratios). `Split`: share of reference regions split over two or more predictions; "
         "`Merged`: share of reference regions inside a prediction that covers two or more; `Side`: merges joining side-by-side "
         "regions (columns), per page; `Missed`: share of references with under 10 % of their ink in any prediction; `False`: "
         "share of kept predictions on no reference; `1-region`: pages where the method returned one region; `Ignored`: "
         "predictions with half their ink on non-text (text view) or on separators, noise and frames (all view).", ""]
    for v, title in (("text", "Text view (primary): references = every TextRegion"),
                     ("all", "All-regions view (secondary): every region but separators, noise and frames, class-agnostic")):
        L += [f"## {title}", ""]
        for s in SETTINGS:
            L += [f"### Setting `{s}`", "",
                  "| Method | Pixel P | Pixel R | Pixel F1 | mIoU | Obj. P | Obj. R | Obj. F1 @0.5 | Obj. F1 (area IoU) | Split | Merged | Side / page | Missed | False | Regions / page (median) | 1-region | Ignored |",
                  "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
            for m in METHODS:
                g = M["results"][f"{s}/{m}/{v}"]
                if not g["pages"]:
                    L.append(f"| {m} |" + " - |" * 16)
                    continue
                L.append(f"| {m} | {g['pix_P']:.3f} | {g['pix_R']:.3f} | {g['pix_F1']:.3f} | {g['mIoU']:.3f} | {g['obj_P_fg']:.3f} | "
                         f"{g['obj_R_fg']:.3f} | **{g['obj_F1_fg']:.3f}** | {g['obj_F1_area']:.3f} | {g['split_ref_share']:.1%} | "
                         f"{g['merged_ref_share']:.1%} | {g['side_merges_per_page']:.2f} | {g['missed_ref_share']:.1%} | "
                         f"{g['false_pred_share']:.1%} | {g['regions_median']:.0f} | {g['one_region']} | {g['n_pred_ignored']} |")
            L.append("")
    L += ["## Ranking (text view)", ""]
    for s in SETTINGS:
        rk = M["ranking_text_view"][s]
        L.append(f"- `{s}`: object F1 {' > '.join(rk['by_obj_F1_fg'])}; pixel F1 {' > '.join(rk['by_pix_F1'])}; mIoU {' > '.join(rk['by_mIoU'])}.")
    if "gt_ink_coverage" in M:
        c = M["gt_ink_coverage"]
        L += ["", "## Sensitivity: incompletely annotated pages", "",
              f"Share of a page's ink inside any ground-truth region: median {c['median']:.3f}, 5th percentile {c['p5']:.3f}. "
              f"{len(c['pages_below_0.5'])} pages are below 0.5 (" + ", ".join(f"{p} {v}" for p, v in c["pages_below_0.5"].items()) +
              "): text there that has no region counts against the methods as false detections. Text view without them:", "",
              "| Setting | Method | Pixel F1 | mIoU | Obj. F1 @0.5 | False |", "| --- | --- | ---: | ---: | ---: | ---: |"]
        for s in SETTINGS:
            for m in METHODS:
                a, b = M["results"][f"{s}/{m}/text"], M["text_view_without_low_coverage_pages"][f"{s}/{m}"]
                L.append(f"| {s} | {m} | {a['pix_F1']:.3f} -> {b['pix_F1']:.3f} | {a['mIoU']:.3f} -> {b['mIoU']:.3f} | "
                         f"{a['obj_F1_fg']:.3f} -> {b['obj_F1_fg']:.3f} | {a['false_pred_share']:.1%} -> {b['false_pred_share']:.1%} |")
    L += ["", "## Runs and time", "",
          "| Setting | Method | Pages ok | Failed | s / page (median) | s / page (max) | Pages with frames removed |",
          "| --- | --- | ---: | ---: | ---: | ---: | ---: |"]
    for s in SETTINGS:
        for m in METHODS:
            g = M["results"][f"{s}/{m}/text"]
            L.append(f"| {s} | {m} | {g['pages_ok']} | {g['pages_failed']} | {g['seconds_median']} | {g['seconds_max']} | {g['pages_with_frames_removed']} |")
    L += ["", "Wall-clock seconds per page for the method alone (no loading or binarisation), one process per page, 7 at a time, on the shared DGX CPUs (load average 120 to 300 on 48 cores during the run), so times are only indicative."]
    (run / "table.md").write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
