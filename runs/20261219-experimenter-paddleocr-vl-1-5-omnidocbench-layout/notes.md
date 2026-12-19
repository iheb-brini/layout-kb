# E-B6-01 add-on: PaddleOCR-VL-1.5 layout stage on OmniDocBench v1.5

Approved by the owner on 2026-12-19 as a short job on GPUs 4-5. The run scores the PaddleOCR-VL-1.5 layout boxes on all 1,355 OmniDocBench v1.5 pages, exactly as r-0393/r-0394 (v1, `runs/20261128-experimenter-paddleocrvl-omnidocbench`).
Our reported rows r-0905..r-0908 copy 1.5's end-to-end numbers from a survey. This is our first run of 1.5.

## What was run
- **Model.** PaddleOCR 3.7.0 with `pipeline_version="v1.5"`: layout model PP-DocLayoutV3, VLM PaddleOCR-VL-1.5-0.9B.
  - paddlex 3.7.2 and paddlepaddle-gpu 3.2.1, the same as the v1 env. paddleocr 3.7.0 already supports v1.5, so only the pipeline config and the weights differ.
  - Weights: PaddleOCR-VL-1.5@c58f4eb0 and PP-DocLayoutV3@241f8bdf, sha256-checked (`env.txt`).
  - The effective PaddleX config is in `paddlex_pipeline_config.yaml`.
- **Layout stage only.** `paddleocrvl_infer.py --pipeline-version v1.5 --layout-only`. It calls the pipeline's own `layout_det_model` as the pipeline does, and the boxes are what the pipeline stores as `layout_det_res`.
  - The VLM stage is not run, so there are no end-to-end metrics.
  - Orientation and unwarping are off. Pipeline default thresholds: 0.3 for every class, where v1 used 0.4-0.5 per class.
  - Axis-aligned `coordinate` boxes are scored.
- **Map and scorer.** The same as r-0393.
  - `convert_to_omnidocbench.py` LABEL_MAP is unchanged, because PP-DocLayoutV3 has the same 25-label `label_list` as PP-DocLayoutV2 (`label_check.json`). That includes the proximity split of figure_title and vision_footnote.
  - Then `odb_layout_eval.py` with `layout_detection.yaml` (the pack file with paths filled in).
  - Toolkit: OmniDocBench v1_5 commit 59b103c4, `detection_eval`, mmeval COCODetection bbox, maxDets 100.
  - Data: HF revision 91fe284b, 1,355 pages, `OmniDocBench.json` sha256 checked by `setup.sh`.
  - The toolkit, data and toolkit env were fetched fresh with `SKIP_PADDLE=1 bash setup.sh` (licence gate already accepted, research use only).

## Checks
- **The scoring chain and the layout-only path reproduce r-0393.** The v1 pipeline was run with `--layout-only` in this env (v1 weights, same pins and sha256 as `setup.sh`) and scored with the freshly built toolkit env.
  - It gives 0.498723 / 0.628455, against 0.498581 / 0.628422 in the 2026-11-28 run. The largest difference on any overall metric is 0.0007, and on any per-data-source mAP 0.0004 (`check_v1_layout_only/`).
  - It has 39,178 raw boxes against 39,175. That is GPU-level noise: the 2026-11-28 run was split over several shared GPUs and chunkings.
- **Layout-only boxes are the full pipeline's boxes.** The full v1.5 pipeline, VLM included, was run on the first 6 pages (`check_layout_only_vs_full_pipeline.json`).
  - On all 6 pages it gives the same boxes, labels and order, and identical coordinates.
  - Scores differ by at most 0.0001 (batch-composition noise).

## Result (toolkit fractions shown as %, all 1,355 pages, 0 failed)

| | coco-map | AP50 | AP75 | title | text | abandon | figure | figure_caption | table | table_caption | table_footnote | isolate_formula | formula_caption |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paddleocr-vl-1-5 (this run)** | **51.54** | **64.92** | 56.58 | 52.57 | 68.54 | 37.93 | 65.94 | 23.42 | 93.51 | 29.08 | 53.49 | 66.27 | 24.65 |
| paddleocr-vl v1 (r-0393/r-0394) | 49.86 | 62.84 | 54.30 | 46.58 | 69.23 | 34.95 | 66.39 | 21.19 | 92.40 | 27.05 | 53.04 | 63.04 | 24.69 |
| difference | +1.68 | +2.08 | +2.28 | +5.99 | -0.69 | +2.98 | -0.45 | +2.23 | +1.11 | +2.03 | +0.45 | +3.23 | -0.04 |

- Most of the gain is title (+6.0), isolate_formula (+3.2), abandon (+3.0) and the caption classes (+2.0 to +2.2). Text and figure are about level.
- By data source (mAP, v1 then v1.5):
  - newspaper 41.71 to 48.86 (+7.2), colorful_textbook 44.61 to 47.24, PPT2PDF 49.91 to 52.29, book 49.97 to 52.26, note 37.47 to 38.67, academic_literature 62.52 to 63.16;
  - exam_paper about level (50.11 to 50.06);
  - lower on magazine (55.94 to 53.64) and research_report (70.04 to 69.06).
- Small-object AP drops (0.296 to 0.251); medium and large rise (`layout_metrics.json`).
- Boxes: 37,898 raw (v1 39,178), of which 7,007 are `inline_formula` (v1 8,145). After the map, 30,426 are scored (v1 30,635) and 7,472 are dropped (`conversion_stats.json`).
- The class map is ours, as for v1. Caption scores depend partly on our proximity split.
- No published layout mAP for PaddleOCR-VL-1.5 on OmniDocBench v1.5 is carded, so there is nothing reported to compare with. The 1.5 rows r-0905..r-0908 are end-to-end metrics.

## Cost
- Scored run: **0.047 GPU-h** (168 s wall, one process on physical GPU 5, pipeline build included). 1,355/1,355 pages ok. 0.110 s/page mean (chunk means). The v1 run, with its VLM stage, took 35.9 s/page.
- Checks on GPU 5: v1 layout-only 130 s; v1.5 full pipeline on 6 pages 73 s (10.1 s/page).
- Peak GPU memory sampled: 11,435 MiB during the scored step and 13,133 MiB in the full-pipeline check.
- All GPU work of this run and the TextBite run together: 1,002 GPU-s = **0.278 GPU-h** of the 8 GPU-h cap. Wall clock 14:46:19-14:56:50 on 2026-12-19.
- GPU work started after GPUs 4 and 5 had been free of compute processes for 300 s (passed 14:45:59).

## Code changes (uncommitted)
- `experiments/E-B6-01/paddleocrvl_infer.py`: new `--layout-only` flag. Without it the script behaves as before.
- `experiments/E-B6-01/setup_vl15.sh`: new; the 1.5 env and weights. `setup.sh` is unchanged.

## Deviations from the 2026-11-28 run
- The VLM stage was not run, so there are no end-to-end metrics and no `examples/`.
- One process on one GPU, all pages; no shards and no RESUME.
- `run.sh` was not used. It is hard-wired to the v1 env and weights. The same predictor, converter and scorer were called by hand (`command.txt`).

## Files
- Predictions: `$DATA_ROOT/_preds/paddleocr-vl-1-5/omnidocbench/`, holding `v15_layout/` (scored, with `layout_omnidocbench.json`), `v1_layout/` and `v15_full6/` (checks), the step timing and the GPU memory samples.
- Toolkit, data and toolkit env: `$DATA_ROOT/_src/OmniDocBench`, `$DATA_ROOT/omnidocbench/raw/v1_5`, `$DATA_ROOT/_envs/omnidocbench`. They were fetched by this run; the paths are the ones `setup.sh` uses.
- The method card `cards/methods/paddleocr-vl-1-5.md` does not exist yet.

## Archive

Raw predictions, v1 checks, scores and logs: Drive `experiments/E-B6-01/paddleocr-vl-1-5-outputs.tar.zst` (md5 09f30ba66dd96431d437f3a76e036caf, 5366 files). Local copies deleted 2026-12-19. Result rows r-1381 to r-1388.
