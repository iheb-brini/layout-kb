# E-B3-07 — unet, muharaf, k=5, draw s0

## What was run
- U-Net ResNet-34 (E-B7-04 recipe), one line-mask channel.
- Few-shot pages (5): BEK1A_27_02r- MUKF7I_01_021r Nasrallah-Al001-010m ST1A_409_06 YS_2F_015i  (splits.json fewshot[5][s0], drawn by the shared data layer).
- Model selection on 5 validation pages (first 5 of splits.json "val"). Test: 66 pages.
- Predictions: PAGE XML per test page (pagexml.py writer); scored by experiments/shared/arabic_lines/score.py, output in eval/score.json and metrics.json "score".
- Post-processing: postprocess.py (same options for both pixel methods); baseline position frac from calib.json (k training pages).

## Differences from the source recipes
- E-B7-04 recipe with one output channel (line mask) instead of three region classes, working scale max side 2048 instead of 0.5, selection by pooled line IoU.

## Checks
- metrics.json timing, peak GPU memory (nvidia-smi every 2 s): 5105 MiB.
- failed_pages.txt lists kraken pages without output (if any).

## Comparison with reported numbers (fill in later, from read_paper leads)
