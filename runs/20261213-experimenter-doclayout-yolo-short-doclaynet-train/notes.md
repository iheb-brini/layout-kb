# 20261213-experimenter-doclayout-yolo-short-doclaynet-train

Experiment E-B2-04, DocLayout-YOLO fine-tuned on DocLayNet train, scored on DocLayNet val and test
with COCO mAP@[.5:.95] (experiments/E-B2-02/eval_coco.py). Schedule: short (15 epochs).

## What differs from the published recipe
- Epochs: 15 instead of 500 (assets/script.sh line 17), to fit the 40 GPU-hour budget. The LR schedule
  (linear decay to lr0*lrf over the run) and close_mosaic=10 are therefore compressed.
- GPUs: 3 x A100 (sized for 32 GB) instead of 8 x A100; batch 24 (8 per GPU); the trainer
  accumulates gradients to nbs=64, so the effective batch is near the published 64.
- Data: our own YOLO conversion of the official DocLayNet COCO files (coco_to_yolo.py), not the prepared
  juliozhao/doclayout-yolo-DocLayNet copy. The paper lists 69,103/6,480/4,994 pages; the DocLayNet README lists
  69,375/6,489/4,999. We use all official pages.
- Evaluation split: the paper evaluates on the DocLayNet **validation** set (arXiv 2410.12628, Sec. 5.1); we report
  val (comparable) and test (the experiment's target). Scoring is pycocotools-style via eval_coco.py on
  predictions from predict_yolo.py (imgsz 1120, conf 0.001, max_det 300), not the trainer's built-in val.

## Cost
Training wall time 82082 s on 3 GPU(s) = 68.402 GPU-hours (4.5601 per epoch).

## Reported numbers to compare (fill from read_paper leads, not here)
-

## Surprises / problems
-
- All 15 epochs trained, but the trainer's final validation crashed (AttributeError: 'Conv' object has no
  attribute 'bn' in G2L_CRM.dilated_conv after model.fuse()). best.pt and last.pt were saved; scoring was then run
  with SCORE_ONLY_RUN (predict_yolo.py does not hit the bug). eval_wall_seconds covers only the scoring call.
