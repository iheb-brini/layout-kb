# 20261128-experimenter-docling-heron-doclaynet

Experiment E-B2-02 (reproduce DocLayNet results from released weights). Method: docling-heron.
Weights: https://huggingface.co/docling-project/docling-layout-heron (revision 8f39ad3c0b4c58e9c2d2c84a38465abf757272d8). Splits scored: test.
Input: 640x640 resize (preprocessor_config.json). Predict args: --conf 0.0 --max-det 300. fp32, batch 8.
Scorer: experiments/E-B2-02/eval_coco.py, pycocotools COCOeval bbox, default parameters.

## Known differences from the reported setting (written before the run)
- Trained on a unified corpus that includes post-processed DocLayNet plus other data (arXiv 2509.11720, Data section); whether DocLayNet test pages were excluded is not stated. Classes 11-16 are dropped before scoring.

## Result vs reported
To fill after the run from metrics.json and the reported rows in results.csv (do not edit metrics.json).

PROVISIONAL (reported value quoted from this pack's README, not yet from a results.csv row): arXiv 2509.11720 Table 3 per README, DocLayNet 11 classes, COCO tools, all scores: 0.699. Ours, test, pycocotools, threshold 0: mAP 68.90 (-1.0 point). Whether heron saw DocLayNet test pages in training is not stated (README owner decision 2).


CURATOR, 2026-11-28 (rows in results/results.csv, kind `reproduced` = from our run): r-0189 (mAP 68.9) and r-0190 (AP50 86.19). Reported rows: r-0043 (0.699) and r-0044 (0.859), same split, COCO-style scorer, no score threshold. Gap: -1.0 point on mAP, +0.29 on AP50. The mAP gap sits exactly on the 1.0-point tolerance and both values are rounded, so the verdict is left to the owner; the method card status is not changed.

## Surprises / problems
- Pack fix before the full run: the first smoke run died with exit 141 in the env.txt block of `run.sh`: `nvidia-smi | head -n 12` under `set -o pipefail` (on this 8-GPU DGX nvidia-smi kept writing after `head` exited and got SIGPIPE). Changed to `nvidia-smi | sed -n 1,12p` with a comment (experiments/E-B2-02/run.sh). No other pack file edited. env.txt "dirty files: 4" = this run.sh edit plus the three run folders being created.
- Setup (setup.sh, 2026-11-28, host p01r10srv02, driver 555.42.02 / CUDA 12.5): PyPI torch 2.5.1+cu124 installed and ran without changes (cuda available True, cuDNN 90100, A100-SXM4-40GB). No TORCH_INDEX_URL needed. DocLayNet val+test fetched with range requests (4,152,165,663 bytes, as planned) and verified: val 6,489 images / 99,816 boxes, test 4,999 / 66,531, 11 classes, 0 PNGs missing. Weight sha256 checks passed.
- Smoke test (SMOKE=20, GPU 0) passed for all three methods; smoke folders moved to $DATA_ROOT/_smoke_runs/E-B2-02/ (not committed).
- The three methods ran in parallel, one GPU each, started 2026-11-28T19:27:54+01:00. GPU memory = nvidia-smi memory.used of the whole device (idle baseline 4 MiB), sampled every 3 s; it includes the CUDA context. GPU 6 (offered later by the owner) was not used: nothing was waiting by then.
- Ran on GPU 3 (CUDA_VISIBLE_DEVICES=3). Wall clock for run.sh (test, incl. scoring): 347 s. predict.py: 214.7 s (0.0429 s/img). Peak GPU memory 2,553 MiB.
- Class map: 11 DocLayNet classes matched by name; classes 11-16 dropped as planned: 118,416 boxes dropped (of 1,499,700 = 4,999 x 300 queries), 1,381,284 kept and scored. 4,999/4,999 images with predictions.
- Title AP is 35.07, far below the other classes (others 52.7-83.6). On test, heron has 147 Title boxes with score > 0.5 against 335 GT Titles, and 10,193 Section-header boxes > 0.5 against 8,550 GT (DocLayout-YOLO: 297 Title, Aryn: 310). The class mapping is by name from config.json and did not stop, so this is in the model's outputs, not a mapping error (UNVERIFIED cause; consistent with a different title/section-header convention in heron's training data).
