# 20261213-experimenter-rtdetrv2-r50-short-doclaynet-train

Experiment E-B2-04, RT-DETRv2-L (R50-vd) fine-tuned on DocLayNet train from its COCO checkpoint, scored on
DocLayNet val and test with COCO mAP@[.5:.95] (experiments/E-B2-02/eval_coco.py). Schedule: short (12 epochs).
Checkpoint used for scoring: best.pth (best val AP by the trainer's own COCO evaluator, EMA weights).

## No published DocLayNet recipe
We found no DETR-family model with a published DocLayNet training recipe (README, "DETR family"). This run uses the
official COCO recipe rtdetrv2_r50vd_6x_coco.yml. Settings set by us (all in rtdetrv2_r50vd_doclaynet.yml):
- num_classes 12 with remap_mscoco_category False (DocLayNet ids 1..11 as labels, index 0 unused)
- epoches 12 instead of 72; augmentation/multiscale stop at epoch 11 (official 71 of 72)
- checkpoint_freq 100000 (only last.pth and best.pth are kept)
- PResNet.pretrained False (backbone comes from the COCO checkpoint)
- input stays 640x640 as in the COCO recipe; DocLayNet pages are 1025x1025, so small text boxes shrink
- GPUs: 2 (total batch 16 kept: 8 per GPU) instead of the README's 4
- evaluation: predict_detr.py (Resize 640, top 300 queries) + eval_coco.py, on val and test

## Cost
Training wall time 109958 s on 2 GPU(s) = 102.848 GPU-hours (8.5707 per epoch).

## Compared with (same scorer, eval_coco.py)
| Model | test mAP | val mAP | Rows |
| --- | ---: | ---: | --- |
| This run, RT-DETRv2-R50, 12 epochs | 76.29 | 75.60 | r-0491..r-0494 |
| DocLayout-YOLO, ours, 15 epochs | 74.49 | 74.47 | r-0487..r-0490 |
| DocLayout-YOLO, released | 76.28 | 78.35 | r-0191..r-0194 |
| Aryn Deformable DETR, released | 74.43 | | r-0195 |
| Docling heron, released (also RT-DETRv2-R50) | 68.90 | | r-0189 |

## Surprises / problems
- Trained in three segments: epochs 0-3 on GPUs 3,4 (paused by the owner on 2026-12-14 at 10:05, partial epoch 4
  thrown away); epoch 4 on 4 GPUs (0-3); epochs 5-11 on GPUs 0,1. Each resume restored model, EMA and optimizer from
  last.pth at an epoch boundary. config.yaml shows only the first segment's GPUs.
- GPU-hours are inflated and say little about the method. The host was CPU-starved throughout (another user on about
  47 of 48 cores). 4 GPUs were slower than 2 (3.7 s against about 1.4-2.5 s per step), and GPU 0 was shared with four jobs of another
  user from 2026-12-16 02:25, which pushed the last epoch to 7 h 25 min (epochs 7-10 took about 3 h 50 min each).
- Val mAP was still rising at the last epoch (trainer's evaluator, epochs 0-11: 56.1, 64.8, 68.2, 70.4, 71.4, 72.1,
  72.7, 73.3, 73.8, 74.3, 74.7, 75.6), so 12 epochs is not the ceiling. The last epoch also switches off strong augmentation.
