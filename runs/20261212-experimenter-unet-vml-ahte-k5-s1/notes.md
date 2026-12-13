# E-B3-07 — unet, vml-ahte, k=5, draw s1

## What was run
- U-Net ResNet-34 (E-B7-04 recipe), one line-mask channel.
- Few-shot pages (5): book2_page5 book2_page6 moc_test_9 moc_train_19 moc_train_4  (splits.json fewshot[5][s1], drawn by the shared data layer).
- Model selection on 2 validation pages (first 5 of splits.json "val"). Test: 10 pages.
- Predictions: PAGE XML per test page (pagexml.py writer); scored by experiments/shared/arabic_lines/score.py, output in eval/score.json and metrics.json "score".
- Post-processing: postprocess.py (same options for both pixel methods); baseline position frac from calib.json (k training pages).

## Differences from the source recipes
- E-B7-04 recipe with one output channel (line mask) instead of three region classes, working scale max side 2048 instead of 0.5, selection by pooled line IoU.

## Checks
- metrics.json timing, peak GPU memory (nvidia-smi every 2 s): 5105 MiB.
- failed_pages.txt lists kraken pages without output (if any).

## Comparison with reported numbers (fill in later, from read_paper leads)
