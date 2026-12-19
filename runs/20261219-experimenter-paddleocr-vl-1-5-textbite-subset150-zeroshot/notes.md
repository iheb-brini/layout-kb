# 20261219-experimenter-paddleocr-vl-1-5-textbite-subset150-zeroshot

Experiment E-B7-03 (zero-shot transfer), add-on approved by the owner on 2026-12-19 as a short job on GPUs 4-5.
It scores PaddleOCR-VL-1.5 (layout boxes only) on the same 150 TextBite test pages as the v1 run
`runs/20261219-experimenter-paddleocr-vl-textbite-subset150-zeroshot` (r-1012/r-1013), with the same views, mapping and scorer.

## What was run
- **Pages and GT.** The same 150 pages (seed 0) as the v1 run. `subset.py draw` gives the same list and order (sha256 of the sorted list `6ba31f54c8265173...`).
  - The GT was rebuilt from Drive `datasets/textbite/coco.zip` (`test.json`, `subset.py filter-coco`). It is byte-identical to the v1 run's `test_subset150.json` (sha256 `30ddf465...`): 150 pages, 2,758 boxes, 22 handwritten.
- **Images.** The 150 JPEGs were extracted from Drive `datasets/textbite/textbite-test-v1.0.2.tar.zst` (stream md5 `20019cf1...`, as the ledger) into `$DATA_ROOT/_work/paddleocr-vl-1-5/textbite/images/`.
  - They are byte-identical (150/150, `cmp`) to the copies another session restored to `$DATA_ROOT/textbite/raw/v1.0.2/images/`. Those were only read.
- **Model.** PaddleOCR 3.7.0 with `pipeline_version="v1.5"`: layout model PP-DocLayoutV3, VLM PaddleOCR-VL-1.5-0.9B.
  - paddleocr 3.7.0 already lists v1.5 (`_AVAILABLE_PIPELINE_VERSIONS = ["v1", "v1.5", "v1.6"]`). The paddleocr, paddlex and paddlepaddle-gpu versions are therefore the same as for v1; only the pipeline config and the weights differ.
  - Weights: PaddleOCR-VL-1.5@c58f4eb0 and PP-DocLayoutV3@241f8bdf, sha256-checked (`env.txt`).
  - The effective PaddleX config is in `paddlex_pipeline_config.yaml`.
- **Layout stage only.** `paddleocrvl_infer.py --pipeline-version v1.5 --layout-only` (new flag, see "Code changes"). It calls the pipeline's own `layout_det_model` the way the pipeline does (`filter_overlap_boxes=False`, `layout_shape_mode="auto"`) on images read by the pipeline's own BGR reader.
  - The pipeline stores exactly that output as `layout_det_res`, so these are the same boxes the v1 run scored, minus the VLM stage.
  - Orientation and unwarping are off. Pipeline default thresholds: 0.3 for every class in v1.5, where v1 used 0.4-0.5 per class.
  - `coordinate` (axis-aligned) is scored; PP-DocLayoutV3's `polygon_points` are ignored.
- **Mapping.** PP-DocLayoutV3 has the same 25-label `label_list` as PP-DocLayoutV2, with the same names and order (`label_check.json`).
  - So `experiments/E-B7-03/mapping_textbite.json` (source `pp-doclayoutv2`) applies unchanged and no 1.5 mapping was written. A copy is in this folder.
  - `view_stats.json` says `source: pp-doclayoutv2`; that is the name of the mapping table.
- **Scoring.** The same commands as the v1 run: `views.py named-from-paddle`, then `views.py build --source pp-doclayoutv2`, then `E-B2-02/eval_coco.py` (pycocotools COCOeval bbox, default parameters, maxDets 100). Values are in %.

## Checks
- **The layout-only path reproduces v1 exactly.** The v1 pipeline was run in this env with `--layout-only` on the same 150 pages (v1 weights, same pins and sha256 as `setup.sh`). Scores: mapped 19.85 / 37.72, agnostic 17.38 / 25.27, 4,332 mapped boxes. That is identical to r-1012/r-1013 and the v1 agnostic score (`check_v1_layout_only/`).
- **Layout-only boxes are the full pipeline's boxes.** The full v1.5 pipeline, VLM included, was run on the first 6 pages of the page list (`check_layout_only_vs_full_pipeline.json`).
  - On all 6 pages it gives the same boxes, labels and order, and identical coordinates.
  - Scores differ by at most 0.0002. That is batch-composition noise: the full-pipeline run used a 6-image batch.

## Results (values in %; the mapped view is primary; same 150 pages, same scorer)

| Method | mapped mAP | mapped AP50 | AP75 | AP text | AP title | AP page-number | AR100 | agnostic mAP | agnostic AP50 | mapped pred boxes | pages with mapped preds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **paddleocr-vl-1-5 (this run)** | **21.49** | **41.12** | 16.43 | 29.47 | 10.36 | 24.65 | 36.20 | 20.07 | 28.81 | 4,086 | 150 |
| paddleocr-vl v1 (r-1012/r-1013) | 19.85 | 37.72 | 14.26 | 25.19 | 8.15 | 26.21 | 34.85 | 17.38 | 25.27 | 4,332 | 149 |
| difference | +1.64 | +3.40 | +2.17 | +4.28 | +2.21 | -1.56 | +1.35 | +2.69 | +3.54 | -246 | |

- v1.5 is better on text (+4.3 AP) and title (+2.2). It is slightly worse on page-number (-1.6), where v1 already had its lead over the DocLayNet detectors.
- The mapping-free agnostic view gains +2.7 mAP. The gain is therefore not an artefact of our class table.
- The lower layout threshold (0.3 instead of 0.4-0.5) does not produce more boxes on these pages: 4,411 raw boxes against 4,595 for v1.
  - v1.5 gives fewer `doc_title` (92 vs 208) and more `paragraph_title` (554 vs 437) boxes. Both map to title.
  - It also gives more `image` (121 vs 81) and `reference_content` (57 vs 16) boxes.
- For context, on the same pages: docling-heron 12.69 / 20.32, DocLayout-YOLO 12.02 / 22.82 (v1 run notes).

## Cost
- Scored run: **0.008 GPU-h** (29 s wall, one process on physical GPU 4, pipeline build included). 150/150 pages ok, 0 failed. 0.114 s/page mean, 0.12 median (chunk means). That compares with 83.5 s/page for v1 with the VLM stage.
- Checks on GPU 4: v1 layout-only 24 s; v1.5 full pipeline on 6 pages 578 s (95 s/page, peak 20,929 MiB sampled).
- All GPU work of this run and the OmniDocBench run together: 1,002 GPU-s = **0.278 GPU-h** of the 8 GPU-h cap. Wall clock 14:46:19-14:56:50 on 2026-12-19.
- Per-process memory of the layout-only runs: 11,424 MiB (nvidia-smi spot check). The unused VLM is loaded too.
- Before the first GPU job, GPUs 4 and 5 had no compute process for 300 s (`wait_gpus_idle.sh`, passed 14:45:59). The other session's degradation sweep had used them until about 14:41.

## Code changes (uncommitted)
- `experiments/E-B6-01/paddleocrvl_infer.py`: new `--layout-only` flag and `layout_only_chunk()`. Without the flag the script behaves as before.
- `experiments/E-B6-01/setup_vl15.sh` (new):
  - it builds the 1.5 env and fetches the 1.5 weights, adapted from `setup.sh` sections 1-2;
  - `PADDLE_WHEEL` installs a local copy of the paddle wheel, because the CDN dropped the 1.9 GB download six times;
  - it pins protobuf 6.33.4, sentencepiece 0.2.2, pillow 12.1.0 and safetensors 0.7.0 back to the v1 env's versions (pip had resolved protobuf 7.37.1 and sentencepiece 0.2.3).
- No change to views.py, subset.py, eval_coco.py or the mapping.

## Deviations
- Layout stage only: the VLM stage was not run (it is not needed for layout boxes). The v1 run ran the full pipeline. The two checks above show that this does not change the boxes.
- The images come from this run's own extraction, byte-identical to the shared copies.

## Files
- Predictions: `$DATA_ROOT/_preds/paddleocr-vl-1-5/textbite-subset150/`, holding `v15_layout/` (scored), `v1_layout/` and `v15_full6/` (checks), the step timing and the GPU memory samples.
- Work files: `$DATA_ROOT/_work/paddleocr-vl-1-5/`: GT, page lists, images, driver and scoring scripts, logs, v1 check weights.
- The method card `cards/methods/paddleocr-vl-1-5.md` does not exist yet.

## Archive

Raw predictions, v1 checks, scores and logs: Drive `experiments/E-B6-01/paddleocr-vl-1-5-outputs.tar.zst` (md5 09f30ba66dd96431d437f3a76e036caf, 5366 files). Local copies deleted 2026-12-19. Result rows r-1381 to r-1388.
