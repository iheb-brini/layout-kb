# E-B3-02 — kraken default baseline segmentation on cBAD 2017 test

## What was run
- kraken 7.2, `segment -bl` with the stock model (kraken/blla.mlmodel, model card
  https://zenodo.org/records/22879549), device cuda:0, output -n, default precision.
- Data: READ-ICDAR2017-cBAD-dataset-v4.zip (Zenodo 1491441), test split, tracks: simple complex,
  limit per track: 0 (0 = all).
- Scoring: TranskribusBaseLineEvaluationScheme v0.1.3 prebuilt jar, txt input, dynamic tolerance.
  Main numbers have no region filter. `simple_region_UNVERIFIED` uses `-r` (see README).
- Numbers: metrics.json. Full tool output with per-page P/R/F: eval/*.txt.
- Examples: examples/ (PAGE XML from kraken, overlays: GT blue, prediction red).

## Deviations and things to check
- Dataset is v4 of the record (adds page regions and page-split separators). The competition
  itself used v3 (Zenodo 1208366, per the record description). Scores may not be comparable 1:1.
- The stock model was trained on cBAD 2019 among others (model card). Whether cBAD 2019 reuses
  any cBAD 2017 test page is not known; treat the score as possibly optimistic until checked.
- Sanity rows (GT vs GT on 20 pages) must read 1.0; if not, the converter or tool is wrong.
- Pages the evaluator could not load are excluded by the tool from the averages: compare
  pages_loaded with pages_total in metrics.json.
- Failed pages (if any): failed_pages_*.txt. They are scored as empty predictions.
- peak GPU memory is nvidia-smi memory.used over all processes on visible GPUs, sampled every 2 s.

## How this run differed from the pack (2026-11-28, DGX p01r10srv02)
- **torch build.** `pip install kraken==7.2` pulled torch 2.14.0+cu130 from PyPI, which cannot start on
  the DGX driver 555.42.02 (CUDA 12.5): "The NVIDIA driver on your system is too old". Replaced in the
  same venv by torch 2.14.0+cu126 and torchvision 0.29.1+cu126 from https://download.pytorch.org/whl/cu126
  (inside kraken's `torch>=2.9,<=2.14`). The CUDA 13 libraries were removed; the CUDA 12 ones were
  reinstalled with `--force-reinstall --no-deps` after a shared cuDNN file was lost. `pip check` clean;
  `env.txt` has the final freeze. kraken itself and the stock model (md5 checked by setup.sh) are unchanged.
- **Dataset download.** Zenodo answered 403 "restricted due to unusual traffic from your network" for the
  DGX network. The owner fetched the zip elsewhere and copied it in; setup.sh checked its size and md5
  against the Zenodo record and extracted it itself.
- **run.sh fix.** `first_img=$(find ... | sort | head -1)` stopped the script with exit 141 (SIGPIPE under
  `set -o pipefail`, the path list is about 70 KB, larger than the pipe buffer). Changed to `sed -n 1p`
  (experiments/E-B3-02/run.sh line 108). No other change to the pack.
- **Parallel segmentation.** run.sh segments on one GPU; to use GPUs 0, 1 and 3, the pages were
  segmented beforehand by `presegment/presegment_parallel.sh` with the same kraken command
  (`kraken -I <chunk>/*.jpg -o .json -n --device cuda:0 segment -bl`, chunks of 100) into the same
  prediction folders. 20 pages per track came from the LIMIT=20 smoke run (also kept: run.sh reuses
  existing predictions by design). run.sh then found 0 pages to segment and only converted, scored and
  wrote this folder, so `segmentation_seconds` in metrics.json is 0; the real times are under
  `timing_presegment`: 1.69 GPU-hours in total, 3.3 s/page (simple) and 4.3 s/page (complex), 40 min wall
  clock. That is above the README's "well under 1 GPU-hour" estimate. Shard lists and gzipped logs are
  in `presegment/`.
- **Polygonizer warnings.** kraken logged "Polygonizer failed on line ..." 683 times over the three
  segmentation logs (about 0.9 % of the 79,764 predicted lines). The native JSON keeps those baselines,
  which is why the pack scores JSON and not PAGE XML.
- **Complex track line counts.** 64,600 predicted baselines against 88,647 in the ground truth, with
  R = 0.887. Worth a look at eval/complex.txt per page before comparing with reported numbers.

## Comparison with reported numbers (fill in later)
Reported numbers come from read_paper leads, not from this pack (experiments/README.md).

| track | our P | our R | our F | reported F | source (url#where) | comment |
| --- | --- | --- | --- | --- | --- | --- |
| simple (A) | 0.9384 | 0.9712 | 0.9545 | none for this model | | row r-0197; for context the review quotes ARU-Net at 0.978 (r-0132) |
| complex (B) | 0.8496 | 0.8867 | 0.8677 | none for this model | | row r-0198; for context the review quotes Jia et al. 2021 at 0.938 (r-0135) |

Curator, 2026-11-28: the two F values are in results/results.csv as r-0197 and r-0198 (kind `reproduced` = from our run). No paper in the knowledge base reports this stock model on cBAD 2017, so there is no verdict.
