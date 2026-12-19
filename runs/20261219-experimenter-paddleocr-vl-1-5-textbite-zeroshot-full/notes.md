# 20261219-experimenter-paddleocr-vl-1-5-textbite-zeroshot-full

Experiment E-B7-03 (zero-shot transfer). Follow-up approved on 2026-12-19 (coordinator), GPUs 4-5, cap 2 GPU-h.
This run scores PaddleOCR-VL-1.5 (layout boxes only) on the full TextBite v1.0.2 test split, all 964 pages. v1 was run the same way as a check (`check_v1_layout_only/`).
Everything except the page set is as in `runs/20261219-experimenter-paddleocr-vl-1-5-textbite-subset150-zeroshot`: env, weights, `--layout-only` predictor, mapping, views and scorer. See that folder's notes for the method and for the layout-only vs full-pipeline check.

## What was run
- **GT.** `coco/test.json` from Drive `datasets/textbite/coco.zip`: 964 pages, 16,397 boxes, classes text, title and page-number. It is byte-identical to `$DATA_ROOT/textbite/coco/test.json`. The page list is `coco/test_pagelist.json`.
- **Images.** The 964 JPEGs in `$DATA_ROOT/textbite/raw/v1.0.2/images`, restored by another session and only read.
  - Before use, each was checked against the corresponding member of Drive `datasets/textbite/textbite-test-v1.0.2.tar.zst`: 964/964 md5-identical, none missing, stream md5 `20019cf1...` as in the ledger (`images_check.json`).
- **v1.5.** `paddleocrvl_infer.py --pipeline-version v1.5 --layout-only`, with PaddleOCR-VL-1.5@c58f4eb0 and PP-DocLayoutV3@241f8bdf. Default thresholds (0.3); orientation and unwarping off.
- **v1 check.** Same script and env, `--pipeline-version v1`, with my own copy of PaddleOCR-VL@dae29965 and PP-DocLayoutV2@b7366822 (`$DATA_ROOT/_work/paddleocr-vl-1-5/v1_weights`, sha256 as in `setup.sh`).
  - The v1 env and weights used by the GPU 0-3 jobs were not touched.
- **Scoring.** `views.py named-from-paddle`, then `views.py build --source pp-doclayoutv2` with `mapping_textbite.json` (unchanged; PP-DocLayoutV3 has the same label list, `label_check.json`), then `E-B2-02/eval_coco.py` (COCOeval bbox, default parameters, maxDets 100). Values are in %.

## Results (values in %; full test split, 964 pages; mapped view is primary)

| Method | mapped mAP | mapped AP50 | AP75 | AP text | AP title | AP page-number | AR100 | agnostic mAP | agnostic AP50 | mapped pred boxes | pages with mapped preds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paddleocr-vl-1-5 (this run)** | **19.76** | **39.81** | 14.57 | 22.33 | 10.90 | 26.05 | 36.06 | 16.49 | 24.57 | 28,460 | 964 |
| paddleocr-vl v1, layout-only (check) | 18.97 | 37.15 | 14.06 | 20.78 | 8.90 | 27.23 | 36.54 | 15.69 | 23.94 | 30,577 | 963 |
| difference | +0.79 | +2.66 | +0.51 | +1.55 | +2.00 | -1.18 | -0.48 | +0.80 | +0.63 | -2,117 | |
| doclayout-yolo (r-0311/r-0312) | 10.19 | 22.30 | | | | | | | | | |
| docling-heron (r-0315/r-0316) | 10.58 | 18.93 | | | | | | | | | |
| aryn-deformable-detr (r-0287/r-0288) | 8.07 | 17.08 | | | | | | | | | |

- The pattern is the same as on the 150-page subset, but the gain is smaller.
  - Subset gains were +1.64 mAP and +3.40 AP50; on the full split v1.5 gains +0.79 mAP and +2.66 AP50.
  - Text and title improve; page-number goes down by about 1 AP.
  - The agnostic view (no mapping) also gains +0.8.
- Box counts: v1.5 predicts fewer boxes (30,645 raw against 32,358 for v1) despite its lower threshold.
  - It gives far fewer `doc_title` (629 vs 1,452) and more `paragraph_title` (4,155 vs 3,319) and `image` (835 vs 605).
- Both PaddleOCR-VL versions are about twice the DocLayNet detectors on the mapped view. The main reasons are page-number and the threshold-limited box count (see the subset run notes).

## Expected value for the v1 full-pipeline run on GPUs 0-3
The v1 layout-only check is the number the full-pipeline full-split run should reproduce: **mapped 18.97 mAP / 37.15 AP50** (text 20.78, title 8.90, page-number 27.23; 30,577 mapped boxes, 963/964 pages with mapped predictions) and **agnostic 15.69 / 23.94** (32,358 boxes).
- `layout_det_res` is the layout output, which does not depend on the VLM stage (12 pages checked in the earlier runs).
- The GPU 0-3 env (`_envs/vlm-parser-paddleocr-vl`) has the same versions and CUDA build: paddleocr 3.7.0, paddlex 3.7.2, paddlepaddle-gpu 3.2.1 cu126, cuDNN 9.5.1.
- Sensitivity to batching: on the 150 subset pages, this full-split run and the subset run (different 16-page chunks) give the same box sets with the same labels on 150/150 pages, for both v1 and v1.5. Scores agree within 1e-4 on 144 pages, and only the reading `order` field differs on some pages. Scored on those 150 pages, the full-split predictions give exactly 19.85 / 37.72 (v1) and 21.49 / 41.12 (v1.5), as the subset runs did.
- Expect an exact match, or at most a difference in the second decimal.

## Cost
- Scored run: **0.045 GPU-h** (162 s wall, one process on physical GPU 4, pipeline build included). 964/964 pages ok, 0 failed. Mean 0.150 s/page, median 0.119 (16-page chunk means).
- The v1 check took 97 s (0.081 s/page). Peak memory sampled: 11,435 MiB (v1.5) and 10,409 MiB (v1).
- Follow-up total, this run and the HORAE run on GPUs 4 and 5: 359 GPU-s = **0.100 GPU-h** of the 2 GPU-h cap. Wall clock 15:07:35-15:11:54 on 2026-12-19.
- GPU work started after GPUs 4 and 5 had been free of compute processes for 300 s (passed 15:07:21).

## Deviations
- Layout stage only (VLM not run), as in the subset run.
- The images are another session's restored copies, checked against the Drive tar and only read.

## Files
- Predictions: `$DATA_ROOT/_preds/paddleocr-vl-1-5/textbite-full/` (`v15_layout/` scored, `v1_layout/` check, step timing, GPU memory samples).
- Work files: `$DATA_ROOT/_work/paddleocr-vl-1-5/` (`textbite/coco`, `run_gpu2.sh`, `score2.sh`, `check_tar_vs_dir.py`, `logs/`, `scores/`).
- The method card `cards/methods/paddleocr-vl-1-5.md` does not exist yet.

## Archive

Raw predictions, v1 checks, scores and logs: Drive `experiments/E-B6-01/paddleocr-vl-1-5-outputs.tar.zst` (md5 09f30ba66dd96431d437f3a76e036caf, 5366 files). Local copies deleted 2026-12-19. Result rows r-1381 to r-1388.
