#!/usr/bin/env python3
"""Orli inference through orli's own API path (kraken SegmentationTaskModel + OrliSegmentationInferenceConfig,
the code orli.pred.segment runs), with precision bf16-true. One model load, pages in manifest order,
restartable. Writes <out>/<key>.json = {"lines": [{"baseline": [[x, y], ...]}], "eos": bool, "seconds": s}
(kraken-native-like, so experiments/E-B3-02/cbad_eval.py `convert` reads it).

Why not the kraken CLI and not `orli test`: see README "Deviations" (both run away to 768 lines/page here).

usage: infer.py --manifest W/manifest.tsv --out W/pred --weights orli_base.safetensors [--device cuda:0] [--precision bf16-true]
"""
import argparse
import json
import time
from pathlib import Path

import torch
from PIL import Image

from kraken.models import load_models
from kraken.tasks.segmentation import SegmentationTaskModel
from orli.configs import OrliSegmentationInferenceConfig


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--weights", required=True)
    ap.add_argument("--device", default="cuda:0")
    ap.add_argument("--precision", default="bf16-true")
    ap.add_argument("--max-lines", type=int, default=768)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = [l.rstrip("\n").split("\t") for l in open(a.manifest)][1:]
    if a.device.startswith("cuda"):
        acc, dev = "gpu", [int(a.device.split(":")[1]) if ":" in a.device else 0]
    else:
        acc, dev = "cpu", 1
    cfg = OrliSegmentationInferenceConfig(accelerator=acc, device=dev, precision=a.precision,
                                          max_predicted_lines=a.max_lines)
    models = load_models(a.weights, tasks=["segmentation"])
    net = models[0]
    task = SegmentationTaskModel(models)
    t_all = time.time()
    done = 0
    for key, img, _gt, _n in rows:
        dst = out / f"{key}.json"
        if dst.is_file() and dst.stat().st_size > 0:
            continue
        t0 = time.time()
        im = Image.open(img)
        seg = task.predict(im, cfg)
        eos = bool(net._last_eos_reached.all().item()) if getattr(net, "_last_eos_reached", None) is not None else None
        rec = {"image": img, "width": im.width, "height": im.height, "eos": eos,
               "seconds": round(time.time() - t0, 3),
               "lines": [{"baseline": [list(p) for p in ln.baseline]} for ln in seg.lines]}
        dst.write_text(json.dumps(rec))
        done += 1
        if done % 50 == 0:
            print(f"[{time.strftime('%H:%M:%S')}] {done} pages, {time.time() - t_all:.0f} s", flush=True)
    print(f"done: {done} new pages in {time.time() - t_all:.0f} s; torch {torch.__version__}, precision {a.precision}")


if __name__ == "__main__":
    main()
