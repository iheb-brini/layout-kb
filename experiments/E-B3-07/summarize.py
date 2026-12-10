#!/usr/bin/env python3
"""E-B3-07 summary: one table, method x dataset x k (mean +- std over the seeded draws), next to
the zero-shot rows of E-B3-06 when their run folders are present; overall, per difficulty bucket
and on the pages unseen by kraken's default model. Standard library only.

Run folders are found by `experiment:` in their config.yaml. Scores are the output of
experiments/shared/arabic_lines/score.py: E-B3-07 keeps it under `score` in metrics.json; for
E-B3-06 runs the `score` key is used if present, otherwise the whole metrics.json.

Because score.py is written by another pack, its key names are not known here (UNVERIFIED).
Sections are found by path: `overall.<metric>`; a path component containing "bucket" or
"difficult" followed by `<bucket>.<metric>`; a component containing "unseen" followed by
`<metric>`. Paths containing "per_page" or "pages" are ignored. Pass --metrics (or
SUMMARY_METRICS="a,b,c") to choose and order the columns; the first one is used for the bucket
and unseen tables.

Usage: summarize.py --runs $KB_ROOT/runs --out-dir <summary run folder> [--smoke]
"""
import argparse
import csv
import json
import math
import os
import re
from pathlib import Path

SKIP = re.compile(r"(^|\.)(per_page|pages|page_ids|per_line)(\.|$)", re.I)


def flat_yaml(path):
    out = {}
    for ln in Path(path).read_text(errors="replace").splitlines():
        m = re.match(r"^([A-Za-z0-9_.-]+):\s*(.*?)\s*$", ln)
        if m and not ln.startswith(" "):
            v = m.group(2).strip().strip('"').strip("'")
            out[m.group(1)] = v
    return out


def flatten(d, pre=""):
    out = {}
    if isinstance(d, dict):
        for k, v in d.items():
            out.update(flatten(v, f"{pre}.{k}" if pre else str(k)))
    elif isinstance(d, (int, float)) and not isinstance(d, bool):
        if not (isinstance(d, float) and math.isnan(d)):
            out[pre] = float(d)
    return out


def sections(flat):
    """-> {'overall': {metric: v}, 'buckets': {bucket: {metric: v}}, 'unseen': {metric: v}}"""
    ov, bk, un = {}, {}, {}
    for path, v in flat.items():
        if SKIP.search(path):
            continue
        parts = path.split(".")
        bi = next((i for i, p in enumerate(parts) if re.search(r"bucket|difficult", p, re.I)), None)
        ui = next((i for i, p in enumerate(parts) if re.search(r"unseen|blla_trained_false", p, re.I)), None)
        oi = next((i for i, p in enumerate(parts) if p.lower() == "overall"), None)
        if bi is not None and bi + 2 <= len(parts) - 1:
            bk.setdefault(parts[bi + 1], {})[".".join(parts[bi + 2:])] = v
        elif ui is not None and ui + 1 <= len(parts) - 1:
            un[".".join(parts[ui + 1:])] = v
        elif oi is not None and oi + 1 <= len(parts) - 1:   # score.py: aggregate.overall.<metric>
            ov[".".join(parts[oi + 1:])] = v
    if not ov:   # no "overall" section: top-level numbers outside buckets/unseen
        for path, v in flat.items():
            parts = path.split(".")
            if SKIP.search(path) or len(parts) > 2 or re.search(r"bucket|difficult|unseen", path, re.I):
                continue
            ov[path] = v
    return {"overall": ov, "buckets": bk, "unseen": un}


def collect(runs, smoke, zs_exp):
    found = {}
    for d in sorted(Path(runs).iterdir()):
        cfgp, mp = d / "config.yaml", d / "metrics.json"
        if not cfgp.is_file() or not mp.is_file():
            continue
        cfg = flat_yaml(cfgp)
        exp = cfg.get("experiment", "")
        if exp not in ("E-B3-07", zs_exp) or cfg.get("kind") == "summary":
            continue
        try:
            m = json.loads(mp.read_text())
        except ValueError:
            continue
        is_smoke = cfg.get("smoke", "").lower() in ("1", "true") or d.name.endswith("-smoke")
        if is_smoke != smoke:
            continue
        if exp == "E-B3-07":
            if m.get("status") != "complete":
                continue
            key = (cfg.get("method"), (cfg.get("dataset") or "").lower(), int(cfg.get("k", 0)), cfg.get("seed"))
            score = m.get("score", {})
            limited = cfg.get("test_limit", "0") not in ("0", "", "none")
        else:
            ds = cfg.get("dataset") or m.get("dataset")
            if not ds:
                continue
            meth = cfg.get("method") or m.get("method") or d.name
            key = (f"zero-shot: {meth}", str(ds).lower(), 0, d.name)
            score = m.get("score", m)
            limited = False
        found[key] = {"run": d.name, "sec": sections(flatten(score)), "limited": limited}   # later dates win
    return found


def stats(vals):
    n = len(vals)
    if not n:
        return None
    mu = sum(vals) / n
    sd = math.sqrt(sum((x - mu) ** 2 for x in vals) / n)
    return {"mean": mu, "std": sd, "n": n}


def fmt(s, pct):
    if not s:
        return "—"
    f = 100.0 if pct else 1.0
    if s["n"] == 1:
        return f"{s['mean'] * f:.2f}"
    return f"{s['mean'] * f:.2f} ± {s['std'] * f:.2f} (n={s['n']})"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--zero-shot-experiment", default="E-B3-06")
    ap.add_argument("--metrics", default=os.environ.get("SUMMARY_METRICS", ""))
    a = ap.parse_args()
    out = Path(a.out_dir); out.mkdir(parents=True, exist_ok=True)
    runs = collect(a.runs, a.smoke, a.zero_shot_experiment)

    groups = {}
    for (meth, ds, k, seed), r in runs.items():
        g = groups.setdefault((ds, k, meth), {"runs": [], "limited": False, "overall": {}, "buckets": {}, "unseen": {}})
        g["runs"].append(r["run"]); g["limited"] |= r["limited"]
        for mname, v in r["sec"]["overall"].items():
            g["overall"].setdefault(mname, []).append(v)
        for b, mm in r["sec"]["buckets"].items():
            for mname, v in mm.items():
                g["buckets"].setdefault(b, {}).setdefault(mname, []).append(v)
        for mname, v in r["sec"]["unseen"].items():
            g["unseen"].setdefault(mname, []).append(v)

    seen = []
    for g in groups.values():
        for mname in g["overall"]:
            if mname not in seen:
                seen.append(mname)
    metrics = [m.strip() for m in a.metrics.split(",") if m.strip()] or seen[:10]
    primary = metrics[0] if metrics else None
    def _is_frac(m):   # a metric is shown x100 when every value of it lies in [0, 1]
        vs = [v for g in groups.values() for v in g["overall"].get(m, [])]
        return bool(vs) and all(0.0 <= v <= 1.0 for v in vs)
    pctm = {m: _is_frac(m) for m in metrics}
    pct = any(pctm.values())

    md = ["# E-B3-07 summary" + (" (SMOKE TEST)" if a.smoke else ""), "",
          f"Runs read: {len(runs)} (E-B3-07 few-shot and {a.zero_shot_experiment} zero-shot). "
          "Few-shot rows: mean ± population std over the seeded page draws (n = draws). "
          "Zero-shot rows (k = 0): one run each. "
          + ("Metrics whose values all lie in [0, 1] are shown ×100. " if pct else "")
          + "`*` = test split cut by TEST_LIMIT, not comparable with the zero-shot rows.", ""]
    if not metrics:
        md.append("No scores found.")
    summary = {"metrics": metrics, "primary": primary, "groups": []}
    order = lambda key: (key[0], 0 if key[2].startswith("zero-shot") else 1, key[2], key[1])  # noqa: E731
    for ds in sorted({k[0] for k in groups}):
        keys = sorted((k for k in groups if k[0] == ds), key=order)
        md += [f"## {ds}", "", "### Overall", "", "| method | k | " + " | ".join(metrics) + " |",
               "| --- | --- | " + " | ".join("---" for _ in metrics) + " |"]
        for key in keys:
            g = groups[key]
            md.append(f"| {key[2]}{'*' if g['limited'] else ''} | {key[1]} | "
                      + " | ".join(fmt(stats(g["overall"].get(m, [])), pctm[m]) for m in metrics) + " |")
        buckets = sorted({b for key in keys for b in groups[key]["buckets"]})
        if primary and buckets:
            md += ["", f"### Per difficulty bucket: {primary}", "",
                   "| method | k | " + " | ".join(buckets) + " |", "| --- | --- | " + " | ".join("---" for _ in buckets) + " |"]
            for key in keys:
                g = groups[key]
                md.append(f"| {key[2]} | {key[1]} | "
                          + " | ".join(fmt(stats(g["buckets"].get(b, {}).get(primary, [])), pctm[primary]) for b in buckets) + " |")
        if primary and any(groups[key]["unseen"] for key in keys):
            md += ["", f"### Pages unseen by kraken's default model: {primary}", "", "| method | k | value |", "| --- | --- | --- |"]
            for key in keys:
                md.append(f"| {key[2]} | {key[1]} | {fmt(stats(groups[key]['unseen'].get(primary, [])), pctm[primary])} |")
        md.append("")
        for key in keys:
            g = groups[key]
            summary["groups"].append({
                "dataset": key[0], "k": key[1], "method": key[2], "runs": g["runs"], "test_limited": g["limited"],
                "overall": {m: stats(v) for m, v in g["overall"].items()},
                "buckets": {b: {m: stats(v) for m, v in mm.items()} for b, mm in g["buckets"].items()},
                "unseen": {m: stats(v) for m, v in g["unseen"].items()}})
    (out / "table.md").write_text("\n".join(md) + "\n")
    (out / "metrics.json").write_text(json.dumps(summary, indent=1))
    with open(out / "long.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["dataset", "k", "method", "section", "bucket", "metric", "mean", "std", "n"])
        for g in summary["groups"]:
            for sec in ("overall", "unseen"):
                for m, s in g[sec].items():
                    if s:
                        w.writerow([g["dataset"], g["k"], g["method"], sec, "", m, s["mean"], s["std"], s["n"]])
            for b, mm in g["buckets"].items():
                for m, s in mm.items():
                    if s:
                        w.writerow([g["dataset"], g["k"], g["method"], "bucket", b, m, s["mean"], s["std"], s["n"]])
    print("\n".join(md))


if __name__ == "__main__":
    main()
