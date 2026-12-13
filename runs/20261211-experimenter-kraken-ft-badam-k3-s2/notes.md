# E-B3-07 — kraken-ft, badam, k=3, draw s2

## What was run
- kraken 7.2 ketos segtrain fine-tuned from the default blla.mlmodel (E-B3-05 recipe, few-shot schedule).
- Few-shot pages (3): qdl__81055_vdc_100023620256.0x000001__img-1494 qdl__81055_vdc_100036339944.0x000001__img-1002 upenn__medren_ljs455_wk1_0062  (splits.json fewshot[3][s2], drawn by the shared data layer).
- Model selection on 5 validation pages (first 5 of splits.json "val"). Test: 80 pages.
- Predictions: PAGE XML per test page (pagexml.py writer); scored by experiments/shared/arabic_lines/score.py, output in eval/score.json and metrics.json "score".

## Differences from the source recipes
- E-B3-05 used quit=fixed, 50 epochs on 288-1100 pages. Here each page is listed 7 times per epoch (copies of its PAGE file), about 1000 optimiser steps in total, quit=fixed; the checkpoint with the best val_metric on the validation pages is used (README Method 1).

## Checks
- metrics.json timing, peak GPU memory (nvidia-smi every 2 s): 6405 MiB.
- failed_pages.txt lists kraken pages without output (if any).

## Comparison with reported numbers (fill in later, from read_paper leads)
