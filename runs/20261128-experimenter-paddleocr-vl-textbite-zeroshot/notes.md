# 20261128-experimenter-paddleocr-vl-textbite-zeroshot

Experiment E-B7-03 (zero-shot transfer). Method: paddleocr-vl. Dataset: textbite, test split (964 pages).
**FAILED** with exit code 143. See log.txt and /home/ihebri/data/layout-kb/_checkpoints/E-B7-03/20261128-experimenter-paddleocr-vl-textbite-zeroshot/full_log.txt.

## Protocol (written before the run)
- Scorer: experiments/E-B2-02/eval_coco.py, pycocotools COCOeval bbox, default parameters (maxDets 100). Values in percent.
- Views (experiments/E-B7-03/views.py): mapped = only the dataset classes in mapping_textbite.json 'mapped_gt_classes';
  agnostic = every GT box and every predicted box as one class 'region'; agnostic-blocks (HORAE) = agnostic without
  GT text_line and single_page; native (fine-tuned) = all dataset classes.
- Class mapping: our own table (mapping_textbite.json, copied here), not an official one. A model class mapped to a
  list is copied once per target class. Boxes mapped to null count only in the agnostic views.
- Boxes are the layout stage (PP-DocLayoutV2) of the full PaddleOCR-VL v1 pipeline, after its per-class thresholds and NMS (as in E-B6-01); the VLM stage also runs and costs most of the time.

## Result vs reported
No reported number exists for this setting; compare across the E-B7-03 runs with summarize.py.

## Surprises / problems
- Data: the owner downloaded the full textbite-dataset.zip (Zenodo 15746283, 11.7 GB) with wget and it was unzipped with CRC checks, instead of the pack's member-by-member range fetch (Zenodo 403). Provenance: $DATA_ROOT/textbite/raw/v1.0.2/.e-b7-03-fetched.
- Stopped by hand (SIGTERM, exit 143) after 0.65 GPU-h: at 141.7 s/page the 964 pages would take ~38 GPU-h, far over the pack's 6 GPU-h per-run limit and its 0.7-2.1 h estimate. Not rerun: this is cut item 2 in the README. A layout-stage-only run (PP-DocLayoutV2 without the VLM) would give the same boxes in seconds per page but is not in the pack. No scores.
- Measured: 0.654 GPU-h, 2354 s wall (gpu_hours is wall time on one GPU).
