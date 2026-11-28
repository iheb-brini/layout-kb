# 20261128-experimenter-doclayout-yolo-doclaynet

Experiment E-B2-02 (reproduce DocLayNet results from released weights). Method: doclayout-yolo.
Weights: https://huggingface.co/juliozhao/DocLayout-YOLO-DocLayNet-Docsynth300K_pretrained (revision 51b2c54a642013022382c3d2bd76e84b07656b4a). Splits scored: test val.
Input: longest side 1120 (letterbox). Predict args: --imgsz 1120 --conf 0.001 --iou 0.7 --max-det 300. fp32, batch 8.
Scorer: experiments/E-B2-02/eval_coco.py, pycocotools COCOeval bbox, default parameters.

## Known differences from the reported setting (written before the run)
- Reported 79.7 mAP is on DocLayNet **val** with the authors' YOLO-format split (69,103/6,480/4,994 pages, arXiv 2410.12628 Sec. 5.1) and scored by the Ultralytics-fork validator, not pycocotools. We score official COCO val (6,489) and test (4,999) with pycocotools.

## Result vs reported
To fill after the run from metrics.json and the reported rows in results.csv (do not edit metrics.json).

PROVISIONAL (reported value quoted from this pack's README, not yet from a results.csv row): README table states DocLayNet val mAP 79.7 / AP50 93.4 (authors' split and Ultralytics-fork validator). Ours, official val, pycocotools: mAP 78.35 / AP50 92.33 (-1.35 / -1.07). Test: 76.28 / 90.52. Different split and scorer, so not a like-for-like comparison.


CURATOR, 2026-11-28 (rows in results/results.csv, kind `reproduced` = from our run): r-0191 and r-0192 (test: mAP 76.28, AP50 90.52), r-0193 and r-0194 (val: mAP 78.35, AP50 92.33). No reported row exists for this 2024 checkpoint: r-0035 (82.3) is the 2026 YOLOv12-based version. The comparison waits for a read_paper lead on arXiv 2410.12628; no verdict.

## Surprises / problems
- Pack fix before the full run: the first smoke run died with exit 141 in the env.txt block of `run.sh`: `nvidia-smi | head -n 12` under `set -o pipefail` (on this 8-GPU DGX nvidia-smi kept writing after `head` exited and got SIGPIPE). Changed to `nvidia-smi | sed -n 1,12p` with a comment (experiments/E-B2-02/run.sh). No other pack file edited. env.txt "dirty files: 4" = this run.sh edit plus the three run folders being created.
- Setup (setup.sh, 2026-11-28, host p01r10srv02, driver 555.42.02 / CUDA 12.5): PyPI torch 2.5.1+cu124 installed and ran without changes (cuda available True, cuDNN 90100, A100-SXM4-40GB). No TORCH_INDEX_URL needed. DocLayNet val+test fetched with range requests (4,152,165,663 bytes, as planned) and verified: val 6,489 images / 99,816 boxes, test 4,999 / 66,531, 11 classes, 0 PNGs missing. Weight sha256 checks passed.
- Smoke test (SMOKE=20, GPU 0) passed for all three methods; smoke folders moved to $DATA_ROOT/_smoke_runs/E-B2-02/ (not committed).
- The three methods ran in parallel, one GPU each, started 2026-11-28T19:27:54+01:00. GPU memory = nvidia-smi memory.used of the whole device (idle baseline 4 MiB), sampled every 3 s; it includes the CUDA context. GPU 6 (offered later by the owner) was not used: nothing was waiting by then.
- Ran on GPU 0 (CUDA_VISIBLE_DEVICES=0). Wall clock for run.sh (test + val, incl. scoring): 626 s. predict.py: test 220.6 s (0.0441 s/img), val 290.1 s (0.0447 s/img). Peak GPU memory 2,817 MiB.
- Class map from the checkpoint names matched DocLayNet 1-11 by name; 0 dropped boxes. Images with at least one prediction: test 4,994/4,999, val 6,482/6,489 (conf 0.001).
- Prediction uses `model.predict` per image (letterbox), not the fork's batched `val` with rect batches (README UNVERIFIED list).
- opencv-python and opencv-python-headless are both installed in the env (pulled by doclayout-yolo/albumentations); `import doclayout_yolo` worked, no libGL error.
