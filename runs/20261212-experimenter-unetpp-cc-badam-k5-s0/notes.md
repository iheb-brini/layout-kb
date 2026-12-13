# E-B3-07 — unetpp-cc, badam, k=5, draw s0

## What was run
- UNet++ ResNet-34 with connectivity-aware loss (Sterzinger et al. 2025), reimplemented from the paper.
- Few-shot pages (5): beinecke__arabic_mss_349__16564248 beinecke__arabic_mss_suppl_166__1200387_1R qdl__81055_vdc_100000000046.0x000087__img-738 qdl__81055_vdc_100000000094.0x00011a__img-1125 walters__w619__W619_000290_300  (splits.json fewshot[5][s0], drawn by the shared data layer).
- Model selection on 5 validation pages (first 5 of splits.json "val"). Test: 80 pages.
- Predictions: PAGE XML per test page (pagexml.py writer); scored by experiments/shared/arabic_lines/score.py, output in eval/score.json and metrics.json "score".
- Post-processing: postprocess.py (same options for both pixel methods); baseline position frac from calib.json (k training pages).

## Differences from the source recipes
- Reimplemented from the paper (the authors' repository has no licence); deviations listed in README Method 2 (8-connected components, validation stride 224, affine on a local window, working scale, selection by pooled IoU).

## Checks
- metrics.json timing, peak GPU memory (nvidia-smi every 2 s): 13917 MiB.
- failed_pages.txt lists kraken pages without output (if any).

## Comparison with reported numbers (fill in later, from read_paper leads)
