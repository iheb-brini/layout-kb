#!/usr/bin/env python3
"""The paper's line metric (orli/metrics.py, what `orli test` reports) on saved predictions.

`orli test` scores in the model's input frame: test_step passes image_size = (W, H) of the input
tensor, 1440 x 1920 for the base model, and GT baselines as fixed polylines of baseline_num_points
(16) points. This script does the same with orli's own functions: every predicted and GT baseline
is resampled to 16 arc-length points, normalised by the original page size, flattened, and given to
orli.metrics.evaluate_page(image_size=(1440, 1920), tol=10.0, match_threshold=0.5) (the
OrliSegmentationTestConfig defaults); pages are macro-averaged with orli.metrics.aggregate_metrics.

usage: orli_metric.py --manifest W/manifest.tsv --pred W/pred --out metrics_orli.json [--per-page pages.tsv]
       orli_metric.py ... --shard I/N --out shardI.json     (pages I, I+N, ...; writes raw page dicts)
       orli_metric.py --manifest W/manifest.tsv --merge shard*.json --out metrics_orli.json [--per-page pages.tsv]
The page loop is pure Python (match_baselines, ~200 us per pred x GT pair), so the full cBAD 2019 test
set takes hours in one process; run shards with OMP_NUM_THREADS=1 and merge.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import torch

import importlib.util
from orli.metrics import evaluate_page, aggregate_metrics

CE_PATH = Path(__file__).resolve().parent.parent / "E-B3-02" / "cbad_eval.py"
spec = importlib.util.spec_from_file_location("cbad_eval", CE_PATH)
ce = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ce)

K = 16
FRAME = (1440, 1920)  # (W, H) of the base model input (user_metadata image_size [1920, 1440] = H, W)


def resample(pts, k=K):
    p = np.asarray(pts, float)
    if len(p) == 1:
        p = np.vstack([p, p])
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    if d[-1] == 0:
        return np.repeat(p[:1], k, 0)
    t = np.linspace(0, d[-1], k)
    return np.c_[np.interp(t, d, p[:, 0]), np.interp(t, d, p[:, 1])]


def to_vec(lines, w, h):
    if not lines:
        return torch.zeros(0, 2 * K)
    v = [(resample(l) / [w, h]).reshape(-1) for l in lines if len(l) >= 1]
    return torch.tensor(np.stack(v), dtype=torch.float32)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--pred", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--per-page")
    ap.add_argument("--shard", help="I/N: score pages I, I+N, ... and write their raw page dicts to --out")
    ap.add_argument("--merge", nargs="+", help="shard outputs to aggregate (no scoring)")
    a = ap.parse_args()
    rows = [l.rstrip("\n").split("\t") for l in open(a.manifest)][1:]
    if a.merge:
        byk = {}
        for f in a.merge:
            byk.update({d["key"]: d for d in json.loads(Path(f).read_text())})
        missing = [r[0] for r in rows if r[0] not in byk]
        assert not missing, f"{len(missing)} pages missing from shards, e.g. {missing[:3]}"
        return finish(a, [byk[r[0]] for r in rows])
    if a.shard:
        i, n = map(int, a.shard.split("/"))
        rows = rows[i::n]
    pages = []
    for key, img, gt_xml, _ in rows:
        rec = json.loads(Path(a.pred, f"{key}.json").read_text())
        w, h = rec["width"], rec["height"]
        pred = to_vec([l["baseline"] for l in rec["lines"]], w, h)
        gt = to_vec(ce.page_baselines(gt_xml), w, h)
        m = evaluate_page(pred_curves=pred, gt_curves=gt, image_size=FRAME, tol=10.0,
                          match_threshold=0.5, num_baseline_points=K)
        m["truncated"] = rec.get("eos") is False
        m["key"], m["eos"] = key, rec.get("eos")
        pages.append(m)
    if a.shard:
        Path(a.out).write_text(json.dumps(pages))
        return
    finish(a, pages)


def finish(a, pages):
    lines_out = ["key\tP\tR\tF\tnum_pred\tnum_gt\teos"]
    for m in pages:
        lines_out.append(f"{m['key']}\t{m['precision']:.4f}\t{m['recall']:.4f}\t{m['f1']:.4f}\t{m['num_pred']}\t{m['num_gt']}\t{m['eos']}")
    agg = aggregate_metrics(pages)
    agg["frame_wh"] = list(FRAME)
    agg["tolerance_px"] = 10.0
    Path(a.out).write_text(json.dumps(agg, indent=2))
    if a.per_page:
        Path(a.per_page).write_text("\n".join(lines_out) + "\n")
    print(json.dumps(agg))


if __name__ == "__main__":
    main()
