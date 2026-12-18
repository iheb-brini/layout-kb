#!/usr/bin/env python3
"""metrics.json, table.md and tuning.md for the E-B3-01 run folder.

usage: summarize.py --run R --work W
  reads  W/tune/eval/*.json (train grid), W/test/eval/*.json (test), W/test/<track>/run_summary.json,
         W/test/<track>/_pages/*.json (per-page timing), W/test/<track>/<setting>/<variant>/ (line counts)
"""
import argparse
import json
import statistics
from pathlib import Path

TRACK = {"simple": "Track A (simple)", "complex": "Track B (complex)"}
SETTING = {"regions": "GT text regions given", "page": "whole page"}
REF = {  # learned methods on the same test split (results/results.csv rows from E-B3-02), for the table
    ("simple", "page"): ("kraken 7.2 blla (stock model), r-0197", 0.9384, 0.9712, 0.9545),
    ("complex", "page"): ("kraken 7.2 blla (stock model), r-0198", 0.8496, 0.8867, 0.8677),
    ("simple", "regions"): ("kraken 7.2 blla, hypotheses filtered to GT regions with -r (E-B3-02 variant, not in results.csv)", 0.9444, 0.971, 0.9575),
}


def load(p):
    return json.loads(Path(p).read_text())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--work", required=True)
    a = ap.parse_args()
    W, R = Path(a.work), Path(a.run)
    variants = load(Path(__file__).resolve().parent / "tune_grid.json")

    # ---- tuning on train
    tune = {}
    for f in sorted((W / "tune" / "eval").glob("*.json")):
        track, rest = f.stem.split("_", 1)
        setting, var = rest.split("__")
        tune.setdefault(var, {})[f"{track}/{setting}"] = load(f)
    cols = ["simple/regions", "simple/page", "complex/page"]
    tl = ["# E-B3-01 parameter choice on cBAD 2017 train pages (every 3rd page: 72 Track A, 90 Track B)", "",
          "cBAD F (Transkribus BaseLineEvaluationScheme v0.1.3, dynamic tolerance). The chosen setting per",
          "method is the one with the highest mean F over the three columns (marked **).", "",
          "| variant | method | params | A, regions F | A, page F | B, page F | mean F |", "| --- | --- | --- | ---: | ---: | ---: | ---: |"]
    best = {}
    rows = []
    for var, d in tune.items():
        fs = [d.get(c, {}).get("F") for c in cols]
        if None in fs:
            continue
        m = sum(fs) / 3
        meth = variants[var][0]
        rows.append((meth, var, fs, m))
        if m > best.get(meth, ("", -1))[1]:
            best[meth] = (var, m)
    for meth, var, fs, m in sorted(rows):
        star = "**" if best[meth][0] == var else ""
        tl.append(f"| {star}{var}{star} | {meth} | `{json.dumps(variants[var][1])}` | {fs[0]:.4f} | {fs[1]:.4f} | {fs[2]:.4f} | {star}{m:.4f}{star} |")
    (R / "tuning.md").write_text("\n".join(tl) + "\n")

    # ---- test
    res = {}
    timing = {}
    for track in ("simple", "complex"):
        td = W / "test" / track
        summ = load(td / "run_summary.json")
        pages = [load(p) for p in sorted((td / "_pages").glob("*.json"))]
        timing[track] = {"pages": summ["pages"], "failed_pages": summ["failed"], "wall_seconds_8_procs": summ["wall_seconds"],
                         "median_prep_seconds": round(statistics.median(p["prep_seconds"] for p in pages if p.get("ok")), 3)}
        for f in sorted((W / "test" / "eval").glob(f"{track}_*.json")):
            setting, meth = f.stem.split("_", 1)[1].split("__")
            d = load(f)
            secs = [p["methods"][f"{setting}/{meth}"]["seconds"] for p in pages if p.get("ok")]
            res[f"{track}/{setting}/{meth}"] = {
                "track": TRACK[track], "setting": SETTING[setting], "method": meth,
                "metric/cbad-baseline-p": d["P"], "metric/cbad-baseline-r": d["R"], "metric/cbad-baseline-f": d["F"],
                "pages_total": d["pages_total"], "pages_loaded": d["pages_loaded"], "load_errors": d["load_errors"],
                "gt_lines": d["gt_lines"], "hypo_lines": d["hypo_lines"],
                "median_seconds_per_page_method_only": round(statistics.median(secs), 3)}
        if (W / "test" / "eval" / f"sanity_{track}.json").is_file():
            res[f"{track}/sanity_gt_vs_gt"] = load(W / "test" / "eval" / f"sanity_{track}.json")
    chosen = {m: {"variant": v, "params": variants[v][1], "train_mean_F": round(s, 4)} for m, (v, s) in best.items()}
    out = {"experiment": "E-B3-01", "unit": "fraction", "split": "test (cBAD 2017 v4, Zenodo 1491441)",
           "evaluator": "TranskribusBaseLineEvaluationScheme v0.1.3 jar, txt input, dynamic tolerance, no -r",
           "score_definition": "P and R averaged over pages; F from the averaged P and R (tool output)",
           "baseline_rule": "polygon_lower_quarter_v1 on the convex hull of each line's component boxes",
           "chosen_on_train": chosen, "results": res, "timing": timing}
    (R / "metrics.json").write_text(json.dumps(out, indent=2))

    # ---- table.md
    t = ["# E-B3-01 — classical baselines on cBAD 2017 test (cBAD metric, Transkribus jar v0.1.3)", "",
         "| track | zones | method | P | R | F | hyp. lines | GT lines | pages |",
         "| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for track in ("simple", "complex"):
        for setting in ("regions", "page"):
            for meth in ("pp", "docstrum", "rlsa"):
                k = f"{track}/{setting}/{meth}"
                if k not in res:
                    continue
                d = res[k]
                t.append(f"| {TRACK[track]} | {SETTING[setting]} | {meth} | {d['metric/cbad-baseline-p']:.4f} | "
                         f"{d['metric/cbad-baseline-r']:.4f} | {d['metric/cbad-baseline-f']:.4f} | {d['hypo_lines']} | "
                         f"{d['gt_lines']} | {d['pages_loaded']}/{d['pages_total']} |")
            if (track, setting) in REF and any(k.startswith(f"{track}/{setting}/") for k in res):
                n, p, r, f = REF[(track, setting)]
                t.append(f"| {TRACK[track]} | {SETTING[setting]} | *{n}* | *{p:.4f}* | *{r:.4f}* | *{f:.4f}* | | | |")
    t += ["", "Methods use the settings chosen on train pages (tuning.md): " +
          "; ".join(f"{m} `{json.dumps(c['params'])}`" for m, c in sorted(chosen.items())) + ".",
          "Italic rows: kraken's learned segmenter on the same pages and scorer (E-B3-02), for comparison."]
    (R / "table.md").write_text("\n".join(t) + "\n")
    print("\n".join(t))


if __name__ == "__main__":
    main()
