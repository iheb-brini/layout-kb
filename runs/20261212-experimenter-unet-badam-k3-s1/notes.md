# E-B3-07 — unet, badam, k=3, draw s1

## What was run
- U-Net ResNet-34 (E-B7-04 recipe), one line-mask channel.
- Few-shot pages (3): qdl__81055_vdc_100023601232__img-3375 walters__w590__W590_000081_300 walters__w621__W621_000158_300  (splits.json fewshot[3][s1], drawn by the shared data layer).
- Model selection on 5 validation pages (first 5 of splits.json "val"). Test: 80 pages.
- Predictions: PAGE XML per test page (pagexml.py writer); scored by experiments/shared/arabic_lines/score.py, output in eval/score.json and metrics.json "score".
- Post-processing: postprocess.py (same options for both pixel methods); baseline position frac from calib.json (k training pages).

## Differences from the source recipes
- E-B7-04 recipe with one output channel (line mask) instead of three region classes, working scale max side 2048 instead of 0.5, selection by pooled line IoU.

## Checks
- metrics.json timing, peak GPU memory (nvidia-smi every 2 s): 5105 MiB.
- failed_pages.txt lists kraken pages without output (if any).

## Comparison with reported numbers (fill in later, from read_paper leads)
