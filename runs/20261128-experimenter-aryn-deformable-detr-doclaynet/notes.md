# 20261128-experimenter-aryn-deformable-detr-doclaynet

Experiment E-B2-02 (reproduce DocLayNet results from released weights). Method: aryn-deformable-detr.
Weights: https://huggingface.co/Aryn/deformable-detr-DocLayNet (revision d5503a90ae08dd43565de6984a5dd7924cad2400). Splits scored: test.
Input: shortest edge 800, longest edge 1333 (preprocessor_config.json). Predict args: --conf 0.0 --max-det 100. fp32, batch 8.
Scorer: experiments/E-B2-02/eval_coco.py, pycocotools COCOeval bbox, default parameters.

## Known differences from the reported setting (written before the run)
- Model card states 57.1 box mAP on DocLayNet without naming the split or scorer.

## Result vs reported
To fill after the run from metrics.json and the reported rows in results.csv (do not edit metrics.json).

PROVISIONAL (reported value quoted from this pack's README, not yet from a results.csv row): model card states 57.1 box mAP on DocLayNet, split and scorer not stated. Ours, test, pycocotools: mAP 74.43 / AP50 90.75, i.e. +17.3 above the card. The card number cannot be checked against a split, so no reproduced/not-reproduced verdict here.


CURATOR, 2026-11-28 (rows in results/results.csv, kind `reproduced` = from our run): r-0195 (mAP 74.43) and r-0196 (AP50 90.75). No reported row and no method card for this model; the model card's 57.1 names no split or scorer. No verdict.

## Surprises / problems
- Pack fix before the full run: the first smoke run died with exit 141 in the env.txt block of `run.sh`: `nvidia-smi | head -n 12` under `set -o pipefail` (on this 8-GPU DGX nvidia-smi kept writing after `head` exited and got SIGPIPE). Changed to `nvidia-smi | sed -n 1,12p` with a comment (experiments/E-B2-02/run.sh). No other pack file edited. env.txt "dirty files: 4" = this run.sh edit plus the three run folders being created.
- Setup (setup.sh, 2026-11-28, host p01r10srv02, driver 555.42.02 / CUDA 12.5): PyPI torch 2.5.1+cu124 installed and ran without changes (cuda available True, cuDNN 90100, A100-SXM4-40GB). No TORCH_INDEX_URL needed. DocLayNet val+test fetched with range requests (4,152,165,663 bytes, as planned) and verified: val 6,489 images / 99,816 boxes, test 4,999 / 66,531, 11 classes, 0 PNGs missing. Weight sha256 checks passed.
- Smoke test (SMOKE=20, GPU 0) passed for all three methods; smoke folders moved to $DATA_ROOT/_smoke_runs/E-B2-02/ (not committed).
- The three methods ran in parallel, one GPU each, started 2026-11-28T19:27:54+01:00. GPU memory = nvidia-smi memory.used of the whole device (idle baseline 4 MiB), sampled every 3 s; it includes the CUDA context. GPU 6 (offered later by the owner) was not used: nothing was waiting by then.
- Ran on GPU 1 (CUDA_VISIBLE_DEVICES=1). Wall clock for run.sh (test, incl. scoring): 492 s. predict.py: 418.4 s (0.0837 s/img). Peak GPU memory 9,021 MiB (above the README's "< 8 GB expected"; batch 8, fp32).
- Class map from config.json id2label: N/A dropped, 11 classes matched by name. 4 boxes of class N/A dropped over the whole test split. 100 boxes per image (top_k 100), 4,999/4,999 images with predictions.
- No missing-key / newly-initialised-weights warnings in log.txt with use_pretrained_backbone=False. Only warning: transformers "Using a slow image processor as use_fast is unset".
- Score on test (74.43 mAP) is 17 points above the model card's 57.1; see "Result vs reported".
