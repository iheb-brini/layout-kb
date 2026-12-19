---
id: method/rtdetrv2
type: method
title: RT-DETRv2
aliases: [rt-detrv2, "RT-DETRv2-S", "RT-DETRv2-M", "RT-DETRv2-M*", "RT-DETRv2-L", "RT-DETRv2-X", rtdetrv2-r50-ours, "RTDetrV2ForObjectDetection"]
blocks: [B2]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2407.17140v1
    where: "s1: arXiv PDF v1 (4 pages, read in full 2026-12-19): Abstract p. 1; Sec. 1 p. 1"
  - url: https://arxiv.org/abs/2407.17140v1
    where: "s2: Sec. 2, 2.1 Framework and 2.2 Training Scheme, p. 2"
  - url: https://arxiv.org/abs/2407.17140v1
    where: "s3: Sec. 3.1 and Table 1, Sec. 3.2, p. 2"
  - url: https://arxiv.org/abs/2407.17140v1
    where: "s4: Table 2 and caption, Tables 3-4, p. 3"
  - url: https://github.com/lyuwenyu/RT-DETR/blob/df2a96c8c3a098567a1149bf0248da6efe6d495d/rtdetrv2_pytorch/README.md
    where: "s5: section 'Model Zoo', table 'Base models', lines 36-42; repository licence Apache-2.0 per https://api.github.com/repos/lyuwenyu/RT-DETR (read 2026-12-19)"
  - url: https://github.com/lyuwenyu/RT-DETR/blob/df2a96c8c3a098567a1149bf0248da6efe6d495d/rtdetrv2_pytorch/configs/rtdetrv2/rtdetrv2_r50vd_6x_coco.yml
    where: "s6: key optimizer (AdamW, backbone lr 0.00001, lr 0.0001, betas [0.9, 0.999], weight_decay 0.0001)"
  - url: results/results.csv
    where: "s7: rows with method = method/rtdetrv2, read 2026-12-19: 40 rows, all kind = reproduced: r-0491..r-0494, r-0527..r-0542, r-0610, r-0611, r-0622, r-0623, r-0629, r-1366..r-1380; no reported rows"
  - url: runs/20261213-experimenter-rtdetrv2-r50-short-doclaynet-train/notes.md
    where: "s8: sections 'No published DocLayNet recipe' and 'Cost'; config.yaml keys repo, commit, source, init"
  - url: runs/20261216-experimenter-rtdetrv2-r50-ours-doclaynet-degraded/notes.md
    where: "s9: whole file (degradation study, 500 DocLayNet test pages)"
  - url: runs/20261219-experimenter-rtdetrv2-r50-ours-doclaynet-degraded-ext/notes.md
    where: "s10: whole file (combined degradations, noise seeds, bootstrap)"
  - url: runs/20261217-experimenter-detectors-same-protocol/notes.md
    where: "s11: whole file (zero-shot M6Doc and D4LA, class-agnostic views)"
  - url: https://arxiv.org/abs/2509.11720v1
    where: "s12: Section 'Object Detectors' pp. 2-3 and Table 2 p. 3 (Docling heron and heron-101 are RT-DETRv2 models); see method/docling-heron"
links: [paper/arxiv-2407.17140, paper/arxiv-2304.08069, method/docling-heron, dataset/doclaynet, dataset/m6doc, dataset/d4la, metric/coco-map, metric/coco-ap50, metric/coco-map-class-agnostic, code/lyuwenyu-rt-detr]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- RT-DETRv2 is an improved Real-Time DEtection TRansformer, built on RT-DETR, introduced in a technical report by Lv et al. (arXiv 2407.17140, July 2024). [s1]
- It is a general-purpose object detector trained and evaluated on COCO; the source paper does not address documents. [s1] [s3]
- In this knowledge base it is used as a page-layout region detector: the Docling heron models are RT-DETRv2 [s12], and our own fine-tune on DocLayNet is the subject of 40 reproduced rows. [s7]
- Curator note (L-000411, 2026-12-19): `paper/arxiv-2509.11720` and `method/docling-heron` linked this method as `method/rt-detrv2`; their links now point to `method/rtdetrv2`, the slug results.csv uses. [s7] [s12]

## Paradigm
- detection (DETR family: an end-to-end real-time detection Transformer whose decoder uses deformable attention). [s1] [s2]

## Inputs / outputs
- Input: an image, evaluated at a fixed 640x640 in the paper. [s4]
- Output: class-labelled boxes with scores, scored with COCO box AP in our rows; our runs keep the top 300 queries (`top_queries: 300` in the run config). [s7] [s8]

## Key idea (≤5 lines)
- Same framework as RT-DETR (efficient hybrid encoder, uncertainty-minimal query selection); only the decoder's deformable attention changes. [s1] [s2]
- Distinct number of sampling points per feature scale in deformable attention. [s2]
- Optional `discrete_sample` operator (rounded offsets, no bilinear interpolation) replacing `grid_sample` for deployment; trained 6x with `grid_sample`, fine-tuned 1x with `discrete_sample`. [s2] [s3]
- Dynamic augmentation (four augmentations off in the last two epochs) and per-size backbone learning rates: S 1e-4, M 5e-5, L 1e-5, X 1e-6, detector 1e-4; AdamW, batch 16, EMA decay 0.9999. [s2] [s3]

## Reported results
- No reported rows in results.csv: the paper reports only COCO val2017 (natural images, out of scope); its numbers are listed in `paper/arxiv-2407.17140`. [s4] [s7]
- COCO val2017 AP for reference: S 47.9, M 49.9, M* 51.9, L 53.4, X 54.3 pct (Table 2). [s4]
- Reproduced (ours), all RT-DETRv2-L (R50-vd) fine-tuned 12 epochs on DocLayNet from the official COCO checkpoint `rtdetrv2_r50vd_6x_coco_ema.pth`, input 640x640: [s7] [s8]
  - DocLayNet full test and val, COCO mAP and AP50: r-0491..r-0494 (test mAP 76.29 pct). [s7] [s8]
  - DocLayNet test, class-agnostic mAP: r-0629. [s7] [s11]
  - Degradation study on 500 DocLayNet test pages (seed 801), single degradations: r-0527..r-0542. [s7] [s9]
  - Combined degradations and noise-seed means on the same 500 pages: r-1366..r-1380. [s7] [s10]
  - Zero-shot transfer with class maps: M6Doc test r-0610, r-0611; D4LA test r-0622, r-0623. [s7] [s11]
- These reproduced rows do not reproduce a paper claim (no DocLayNet number exists in the source), so the card is not marked `reproduced` (it is `verified`: claims checked against sources by curator L-000411). [s4] [s7]
- The 12-epoch schedule is shorter than the official 72-epoch COCO recipe; no published DocLayNet recipe exists. [s7] [s8]

## Code / weights
- Official code: https://github.com/lyuwenyu/RT-DETR, directory `rtdetrv2_pytorch`, Apache-2.0 (`code/lyuwenyu-rt-detr`, no card yet; check_code lead proposed by L-000164, accepted p2 by curator L-000411). [s1] [s5]
- COCO checkpoints for S, M*, M, L, X are linked from the README Model Zoo; README labels M and M* the other way round from the paper, and lists S at 48.1 AP. [s4] [s5]
- RT-DETRv2-L COCO config: AdamW, backbone lr 1e-5, lr 1e-4, weight decay 1e-4. [s6]
- Our runs used repo commit df2a96c8c3a098567a1149bf0248da6efe6d495d. [s8]

## Compute
- Params and speed (T4 GPU, TensorRT FP16, batch 1, 640x640): S 20 M, 217 FPS; M 31 M, 161 FPS; M* 36 M, 145 FPS; L 42 M, 108 FPS; X 76 M, 74 FPS. [s4]
- GPU memory and training time: not stated in the paper. [s1] [s3]
- Our 12-epoch DocLayNet fine-tune of RT-DETRv2-L took 102.848 GPU-h on A100s, inflated by host and sharing problems (see run notes). [s7] [s8]
