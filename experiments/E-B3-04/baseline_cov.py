#!/usr/bin/env python3
"""E-B3-04: pixel view of baselines ("baseline pixel coverage"), no line identity.

    python3 baseline_cov.py --jobs jobs.json --out-dir DIR [--workers 8]

jobs.json: [{"name", "gt_dir", "pred_dir", "pages": [ids]}]. GT and predictions are PAGE XML
(<id>.xml); predictions are read with the shared scorer's own reader (score.py pred_lines), so a line
without a baseline gets the same derived baseline as in the cBAD scoring.

Definition (per page, then pooled over pages):
  every baseline polyline is sampled every 1 px of arc length (endpoints included);
  s = page line spacing = median distance from each GT baseline midpoint to the nearest other one
      (alines.page_line_spacing, the rule the shared layer uses for derived bands; >= 10 px);
  tolerance t = TOL_FRAC * s, at least 3 px (TOL_FRAC = 0.25 primary; 0.1 and 0.5 also counted);
  P = share of predicted baseline points within t of some GT baseline point,
  R = share of GT baseline points within t of some predicted baseline point,
  pooled P = sum of covered pred points / sum of pred points over pages (R likewise), F = 2PR/(P+R).
Nothing ties a predicted point to one GT line, so merged or broken lines are not penalised: only
where ink-baseline pixels are and are not. This is the baseline counterpart of the polygon pixel IU.
"""
import argparse
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "shared" / "arabic_lines"))
import alines as A  # noqa: E402
import score as S  # noqa: E402

TOL_FRACS = (0.1, 0.25, 0.5)


def sample(polys):
    out = []
    for b in polys:
        b = np.asarray(b, float)
        if len(b) < 2:
            continue
        for p0, p1 in zip(b[:-1], b[1:]):
            n = max(1, int(np.ceil(np.hypot(*(p1 - p0)))))
            t = np.linspace(0, 1, n, endpoint=False)[:, None]
            out.append(p0 + t * (p1 - p0))
        out.append(b[-1:])
    return np.concatenate(out) if out else np.zeros((0, 2))


def page_counts(gt_path, pred_path):
    g = A.read_page(gt_path)
    gbl = [l["baseline"] for l in g["lines"] if len(l["baseline"]) >= 2]
    pl, info = S.pred_lines(pred_path, g["height"])
    pbl = [l["baseline"] for l in pl if len(l["baseline"]) >= 2]
    s = A.page_line_spacing(gbl, g["height"])
    gp, pp = sample(gbl), sample(pbl)
    row = {"n_gt": len(gbl), "n_pred": len(pbl), "spacing": s, "gt_pts": len(gp), "pred_pts": len(pp),
           "pred_missing": info["missing"], "pred_baselines_derived": info["baselines_derived"]}
    dg = cKDTree(gp).query(pp, k=1)[0] if len(gp) and len(pp) else np.full(len(pp), np.inf)
    dp = cKDTree(pp).query(gp, k=1)[0] if len(gp) and len(pp) else np.full(len(gp), np.inf)
    for f in TOL_FRACS:
        t = max(3.0, f * s)
        row[f"pred_cov@{f}"] = int((dg <= t).sum())
        row[f"gt_cov@{f}"] = int((dp <= t).sum())
    return row


def one_job(job):
    rows = {}
    for pid in job["pages"]:
        rows[pid] = page_counts(Path(job["gt_dir"]) / f"{pid}.xml", Path(job["pred_dir"]) / f"{pid}.xml")
    return job["name"], rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    jobs = json.loads(Path(a.jobs).read_text())
    od = Path(a.out_dir)
    od.mkdir(parents=True, exist_ok=True)
    todo = [j for j in jobs if not (od / f"{j['name']}.json").is_file()]
    print(f"{len(jobs)} jobs, {len(todo)} to do", flush=True)
    with ProcessPoolExecutor(a.workers) as ex:
        for i, (name, rows) in enumerate(ex.map(one_job, todo), 1):
            (od / f"{name}.json").write_text(json.dumps(rows))
            print(f"  {i}/{len(todo)} {name}", flush=True)


if __name__ == "__main__":
    main()
