#!/usr/bin/env python3
"""One table across methods x datasets x difficulty buckets for E-B3-06 (and any later run
folder whose metrics.json has the same layout, e.g. E-B3-07 few-shot runs with --experiment).

    python summarize.py --runs-dir $KB_ROOT/runs --out-dir $KB_ROOT/runs/<date>-experimenter-arabic-lines-zeroshot-summary

For each (method, dataset) the newest run folder (by name) with matching experiment and limit is used.
Writes summary.csv (long format: one row per method x dataset x group), summary.md (overall table,
blla_trained=false table, bucket tables), metrics.json (same rows), config.yaml, command.txt,
env.txt, log.txt, notes.md.
"""
import argparse
import csv
import json
import platform
import subprocess
import sys
from pathlib import Path

COLS = [("cbad_P", "metric/cbad-baseline-p"), ("cbad_R", "metric/cbad-baseline-r"), ("cbad_F", "metric/cbad-baseline-f"),
        ("LIU", "metric/line-iou"), ("DR", "metric/detection-rate"), ("RA", "metric/recognition-accuracy"),
        ("FM", "metric/line-f-measure"), ("PIU", "metric/pixel-iou"),
        ("merges_per_100", "merges_per_100_gt_lines"), ("splits_per_100", "splits_per_100_gt_lines")]
TAGS = ("line_density", "touching_rate", "curvature", "orientation_spread", "marginal_share")


def f4(v):
    return "–" if v is None else f"{v:.3f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--experiment", default="E-B3-06")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    log = []
    latest = {}
    for mj in sorted(Path(a.runs_dir).glob("*/metrics.json")):
        try:
            m = json.loads(mj.read_text())
        except (OSError, ValueError):
            continue
        if m.get("experiment") != a.experiment or int(m.get("limit") or 0) != a.limit or "aggregate" not in m:
            continue
        key = (m.get("method") or m.get("label", "?"), m.get("dataset") or "?")
        latest[key] = (mj.parent.name, m)   # sorted glob: later folder names win
    rows = []
    for (meth, ds), (run, m) in sorted(latest.items()):
        groups = [("overall", m["aggregate"]["overall"]), ("blla_trained=false", m["aggregate"]["blla_trained_false"])]
        for tag in TAGS:
            for b, g in (m.get("by_bucket", {}).get(tag) or {}).items():
                groups.append((f"{tag}={b}", g))
        fl = m.get("flags", {})
        for name, g in groups:
            r = {"dataset": ds, "method": meth, "group": name, "pages": g.get("pages"), "run": run,
                 "pred_baselines_derived_share": round(fl.get("pred_baselines_derived_share", 0.0), 4),
                 "gt_baselines": m.get("gt_baselines"), "gt_polygons": m.get("gt_polygons")}
            for c, k in COLS:
                r[c] = g.get(k)
            rows.append(r)
        log.append(f"{run}: {meth} {ds}")
    out = Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    fields = ["dataset", "method", "group", "pages"] + [c for c, _ in COLS] + \
             ["pred_baselines_derived_share", "gt_baselines", "gt_polygons", "run"]
    with open(out / "summary.csv", "w", newline="") as fp:
        w = csv.DictWriter(fp, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    (out / "metrics.json").write_text(json.dumps({"experiment": a.experiment, "limit": a.limit, "rows": rows}, indent=1))

    methods = sorted({r["method"] for r in rows})
    datasets = sorted({r["dataset"] for r in rows})
    cell = {(r["dataset"], r["method"], r["group"]): r for r in rows}
    md = [f"# {a.experiment} summary (limit {a.limit or 'none'})", "",
          "Cells: cBAD F / line IoU / line FM (fractions). `*` = cBAD on baselines derived from predicted "
          "polygons (rule polygon_lower_quarter_v1); `†` = GT baselines derived from GT polygons; "
          "`–` = not available (e.g. polygon metrics on BADAM, whose GT has baselines only).", ""]

    def table(group, title):
        md.extend([f"## {title}", "", "| dataset | pages | " + " | ".join(methods) + " |",
                   "| --- | --- | " + " | ".join("---" for _ in methods) + " |"])
        for ds in datasets:
            cs, pages = [], ""
            for me in methods:
                r = cell.get((ds, me, group))
                if not r:
                    cs.append("")
                    continue
                pages = r["pages"]
                star = "*" if r["pred_baselines_derived_share"] > 0.5 else ""
                dag = "†" if r["gt_baselines"] in ("derived", "partly_derived") else ""
                cs.append(f"{f4(r['cbad_F'])}{star}{dag} / {f4(r['LIU'])} / {f4(r['FM'])}")
            md.append(f"| {ds} | {pages} | " + " | ".join(cs) + " |")
        md.append("")

    table("overall", "All test pages")
    table("blla_trained=false", "Pages the kraken default model did not train on")
    for tag in TAGS:
        md.extend([f"## By {tag} bucket", "", "| dataset | bucket | pages | " + " | ".join(methods) + " |",
                   "| --- | --- | --- | " + " | ".join("---" for _ in methods) + " |"])
        for ds in datasets:
            for b in ("low", "mid", "high", "na"):
                rs = [cell.get((ds, me, f"{tag}={b}")) for me in methods]
                if not any(rs):
                    continue
                pages = next(r["pages"] for r in rs if r)
                md.append(f"| {ds} | {b} | {pages} | " + " | ".join(
                    (f"{f4(r['cbad_F'])} / {f4(r['LIU'])} / {f4(r['FM'])}" if r else "") for r in rs) + " |")
        md.append("")
    (out / "summary.md").write_text("\n".join(md))
    (out / "config.yaml").write_text(f"experiment: {a.experiment}\nkind: summary\nlimit: {a.limit}\n"
                                     f"runs_dir: {a.runs_dir}\nruns_used: {len(latest)}\n")
    (out / "command.txt").write_text(" ".join([sys.executable] + sys.argv) + "\n")
    try:
        commit = subprocess.run(["git", "-C", str(Path(__file__).parent), "rev-parse", "HEAD"],
                                capture_output=True, text=True).stdout.strip()
    except OSError:
        commit = "unknown"
    (out / "env.txt").write_text(f"python {platform.python_version()}\ncode commit {commit}\n")
    (out / "log.txt").write_text("\n".join(log) + "\n")
    (out / "notes.md").write_text(
        f"# {a.experiment} summary\n\nBuilt by experiments/E-B3-06/summarize.py from {len(latest)} run folders "
        f"(listed in log.txt). Per-run details, flags and deviations are in each run's notes.md. "
        f"Reported numbers are compared in the run folders' notes.md, not here.\n")
    print(f"{len(latest)} runs -> {out / 'summary.md'}")


if __name__ == "__main__":
    main()
