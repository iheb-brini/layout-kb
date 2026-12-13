# E-B3-07 — unet, badam, k=5, draw s0

## What was run
- U-Net ResNet-34 (E-B7-04 recipe), one line-mask channel.
- Few-shot pages (5): beinecke__arabic_mss_349__16564248 beinecke__arabic_mss_suppl_166__1200387_1R qdl__81055_vdc_100000000046.0x000087__img-738 qdl__81055_vdc_100000000094.0x00011a__img-1125 walters__w619__W619_000290_300  (splits.json fewshot[5][s0], drawn by the shared data layer).
- Model selection on 5 validation pages (first 5 of splits.json "val"). Test: 80 pages.
- Predictions: PAGE XML per test page (pagexml.py writer); scored by experiments/shared/arabic_lines/score.py, output in eval/score.json and metrics.json "score".
- Post-processing: postprocess.py (same options for both pixel methods); baseline position frac from calib.json (k training pages).

## Differences from the source recipes
- E-B7-04 recipe with one output channel (line mask) instead of three region classes, working scale max side 2048 instead of 0.5, selection by pooled line IoU.

## Checks
- metrics.json timing, peak GPU memory (nvidia-smi every 2 s): 5299 MiB.
- failed_pages.txt lists kraken pages without output (if any).

## Comparison with reported numbers (fill in later, from read_paper leads)
