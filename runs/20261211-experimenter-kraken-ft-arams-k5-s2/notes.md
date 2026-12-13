# E-B3-07 — kraken-ft, arams, k=5, draw s2

## What was run
- kraken 7.2 ketos segtrain fine-tuned from the default blla.mlmodel (E-B3-05 recipe, few-shot schedule).
- Few-shot pages (5): book_12_page_022 book_16_page_220 book_19_page_008 book_21_page_234 book_24_page_021  (splits.json fewshot[5][s2], drawn by the shared data layer).
- Model selection on 5 validation pages (first 5 of splits.json "val"). Test: 314 pages.
- Predictions: PAGE XML per test page (pagexml.py writer); scored by experiments/shared/arabic_lines/score.py, output in eval/score.json and metrics.json "score".

## Differences from the source recipes
- E-B3-05 used quit=fixed, 50 epochs on 288-1100 pages. Here each page is listed 4 times per epoch (copies of its PAGE file), about 1000 optimiser steps in total, quit=fixed; the checkpoint with the best val_metric on the validation pages is used (README Method 1).

## Checks
- metrics.json timing, peak GPU memory (nvidia-smi every 2 s): 5969 MiB.
- failed_pages.txt lists kraken pages without output (if any).

## Comparison with reported numbers (fill in later, from read_paper leads)
