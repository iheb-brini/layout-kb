# 20261219-experimenter-paddleocr-vl-1-5-horae-lsv2-zeroshot

Experiment E-B7-03 (zero-shot transfer). Follow-up approved on 2026-12-19 (coordinator), GPUs 4-5, cap 2 GPU-h.
This run scores PaddleOCR-VL-1.5 (layout boxes only) on HORAE-LSv2, test split of the E-B7-03 pack (109 pages), with the views, mapping and scorer of r-0317/r-0318 (`runs/20261128-experimenter-paddleocr-vl-horae-lsv2-zeroshot`, v1 full pipeline).
v1 was run the same way, layout only, as a reproduction check (`check_v1_layout_only/`).
The env, weights and `--layout-only` predictor are those of `runs/20261219-experimenter-paddleocr-vl-1-5-textbite-subset150-zeroshot`.

## What was run
- **Data.** Drive `datasets/horae-lsv2/horae-lsv2.zip` (`resources/drive_catalog.yaml` id ds-horae-lsv2). Its md5 `baa94bbf...` equals the catalog's.
  - The zip holds the data as E-B7-03 `setup.sh` / `prep_data.py` prepared it: `coco/test.json` and `raw/images`. That includes `HORAE_SIZE_MISMATCH=scale` for the 46 pages downscaled by IIIF.
  - Only `coco/` and `raw/images/` were unzipped, into `$DATA_ROOT/_work/paddleocr-vl-1-5/horae/data/`.
  - `test.json` has 109 pages and 4,366 boxes, the same counts as in the v1 run's `view_stats.json`. Its page list (`test_pagelist.json`) matches it, and every image is present.
- **v1.5.** `paddleocrvl_infer.py --pipeline-version v1.5 --layout-only` (PaddleOCR-VL-1.5@c58f4eb0, PP-DocLayoutV3@241f8bdf, default threshold 0.3, orientation and unwarping off).
- **v1 check.** The same command with `--pipeline-version v1` and PaddleOCR-VL@dae29965 + PP-DocLayoutV2@b7366822 (sha256 as in `setup.sh`).
- **Scoring.** As r-0317: `views.py named-from-paddle`, then `views.py build --source pp-doclayoutv2 --mapping mapping_horae-lsv2.json`, then `E-B2-02/eval_coco.py` on the mapped, agnostic and agnostic-blocks views. Values are in %.
  - The mapping is unchanged; PP-DocLayoutV3 has the same label list (`label_check.json`).

## Results (values in %; 109 test pages; mapped view is primary)

| | mapped mAP | AP50 | AP75 | AP text | AP rubrication | AP miniature | AP initial | AP decoration | AR100 | agnostic mAP / AP50 | agnostic-blocks mAP / AP50 | mapped pred boxes | pages with mapped preds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paddleocr-vl-1-5 (this run)** | **9.02** | **13.51** | 9.32 | 39.25 | 0.40 | 0.81 | 0.07 | 4.58 | 13.83 | 3.32 / 5.00 | 6.70 / 9.83 | 620 | 109 |
| paddleocr-vl v1, layout-only (check) | 7.57 | 12.32 | 7.99 | 33.26 | 0.00 | 3.00 | 0.40 | 1.21 | 12.94 | 2.41 / 3.66 | 5.32 / 8.70 | 481 | 108 |
| paddleocr-vl v1, full pipeline (r-0317/r-0318) | 7.60 | 12.32 | 8.05 | 33.41 | 0.00 | 3.00 | 0.40 | 1.21 | 13.01 | 2.41 / 3.66 | 5.35 / 8.70 | 481 | 108 |

- v1.5 vs v1 (r-0317): mapped +1.42 mAP, +1.19 AP50. Nearly all of the gain is text (+5.8 AP) and decoration (+3.4).
  - Miniature (3.00 to 0.81) and initial (0.40 to 0.07) drop.
  - Both views without the class table also gain: agnostic +0.91 and agnostic-blocks +1.35.
- v1.5 predicts more picture-type boxes (`image` 81 vs 34). Through the table they are copied to miniature, initial and decoration. They help decoration and hurt the other two.
- All values stay low. HORAE's classes (text blocks, rubrics, illuminated initials, miniatures, decorations) are a poor fit for a modern-document layout model.

## v1 reproduction check (r-0317/r-0318)
- **AP50 is reproduced exactly (12.32).** mAP is 7.57 against 7.60. The other two views match at AP50 (3.66 and 8.70); agnostic mAP is equal (2.41) and agnostic-blocks is 5.32 against 5.35.
- The predictions are the same set of boxes. Both runs have 442 raw boxes on 109 pages, the same count for every label (`check_v1_layout_only/view_stats.json` vs the v1 folder), and 481 mapped boxes on 108 pages.
  - Four per-class APs are identical. Only text AP moves (33.26 vs 33.41), and AP75 (7.99 vs 8.05) moves more than AP50 (equal).
  - So the box coordinates (and possibly scores) differ slightly, which matters only at strict IoU thresholds.
- **Why.** The 2026-11-28 v1 run used a different CUDA build of the same Paddle version. Its env.txt lists `nvidia-cublas-cu11 11.11.3.6` and `nvidia-cudnn-cu11 8.9.6.50`, the cu118 wheel. This env is cu126 (cuDNN 9.5.1), so the layout model's kernels differ and boxes move by a few pixels.
  - The same pattern appears in the other checks:
    - The TextBite subset v1 run was made in a cu126 env, and the layout-only check reproduces it exactly (19.85 / 37.72, identical boxes).
    - The OmniDocBench v1 run was made in a cu118 env (E-B6-01 notes), and the check differs by 0.014 mAP points.
  - The layout-only path itself does not change the boxes: on 12 pages the full pipeline gave identical boxes, labels and coordinates.
  - The raw v1 HORAE predictions (`_checkpoints/E-B7-03/...horae-lsv2-zeroshot/paddle`) are not in any Drive archive I could find. I searched the catalog, the smoke-run archive and the aborted-run archive, so a box-by-box comparison was not possible.
  - Confirming the cause directly would take a v1 rerun in a cu118 env. It was not done; it would cost a 1.9 GB wheel download and about 2 GPU-min.

## Cost
- Scored run: **0.010 GPU-h** (35 s wall, one process on physical GPU 5, pipeline build included). 109/109 pages ok, 0 failed. Mean 0.221 s/page, median 0.219. The v1 full pipeline took about 40 s/page.
- The v1 check took 65 s. Peak memory sampled: 11,433 MiB.
- Follow-up total, this run and the TextBite full split: 359 GPU-s = **0.100 GPU-h** of the 2 GPU-h cap. Wall clock 15:07:35-15:11:54. GPU work started after GPUs 4 and 5 had been free for 300 s (passed 15:07:21).

## Deviations
- Layout stage only (VLM not run).
- The data come from the Drive zip of the prepared data, not from a fresh `setup.sh` / `prep_data.py` run.

## Files
- Predictions: `$DATA_ROOT/_preds/paddleocr-vl-1-5/horae-lsv2/` (`v15_layout/` scored, `v1_layout/` check, step timing, GPU memory samples).
- Data and work files: `$DATA_ROOT/_work/paddleocr-vl-1-5/horae/` (`dl/horae-lsv2.zip`, `data/horae-lsv2/{coco,raw/images}`, `smoke/` holding the two `_infra` archives searched for v1 raw predictions).
- The method card `cards/methods/paddleocr-vl-1-5.md` does not exist yet.

## Archive

Raw predictions, v1 checks, scores and logs: Drive `experiments/E-B6-01/paddleocr-vl-1-5-outputs.tar.zst` (md5 09f30ba66dd96431d437f3a76e036caf, 5366 files). Local copies deleted 2026-12-19. Result rows r-1381 to r-1388.
