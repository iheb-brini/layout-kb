---
id: method/table-transformer
type: method
title: "Table Transformer (TATR)"
aliases: ["TATR", "Table Transformer", "DETR for table extraction", "TATR-v1.0", "TATR-v1.1"]
blocks: [B5]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s1: Abstract, p. 1; Sec. 1 contributions, p. 3 (DETR applied to TD, TSR and FA)"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s2: Sec. 4 'Proposed Model', pp. 6-7; Figure 4, p. 7"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s3: Appendix 9.1 'Training Details', pp. 9-10"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s4: Appendix 9.2 'Inference' and 9.3 'Scoring', p. 10"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s5: Sec. 5 'Experiments', pp. 7-8; Table 3, p. 7; Table 4, p. 8"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/README.md
    where: "s6: README at commit 16d124f (2023-09-07): lines 1-15 (name 'Table Transformer (TATR)', 'First proposed in' the PubTables-1M paper, needs separate text extraction), News lines 19-33, 'Pre-trained Model Weights' tables (file names, 110 MB each), 'Evaluation Metrics' tables. Repo licence MIT (GitHub API). Read 2026-12-19"
  - url: results/results.csv
    where: "s7: rows with method = method/table-transformer, read 2026-12-19: r-0692..r-0726, r-1502..r-1531 and r-1895..r-1902 reported, r-0249..r-0284 and r-0727..r-0755 reproduced"
  - url: https://arxiv.org/abs/2203.12555v3
    where: "s8: GriTS paper, Sec. 4 p. 10 (TATR trained on PubTables-1M for 20 epochs, one model saved per epoch) and Table 2, p. 10 (GriTS_Con and its upper bound per epoch, entire test set). Added by curator L-000413, 2026-12-19"
links: [paper/arxiv-2110.00061, dataset/pubtables-1m, dataset/glosat, concept/table-canonicalization, metric/coco-map, metric/grits-top, metric/grits-con, metric/grits-loc, metric/acc-con, metric/adj-con, metric/teds]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- An image-based table extraction model: DETR object detectors for table detection (TD) and for joint table structure recognition and functional analysis (TSR + FA) [s1] [s2]
- Introduced in the PubTables-1M paper (Smock, Pesala, Abraham); the name "Table Transformer (TATR)" comes from the official repository [s1] [s6]
- Text is not predicted; the repository's inference code needs words from OCR or the PDF as a separate input [s6]

## Paradigm

- detection (DETR, transformer encoder-decoder object detector) [s2]

## Inputs / outputs

- TD input: page image rendered with maximum side 1000 px; output: boxes of class `table` or `table rotated` [s2] [s3]
- TSR + FA input: table crop from a page rendered at maximum side 1000 px, padded by up to 30 px per side [s3]
- TSR + FA output: boxes of six classes: table, table column, table row, table column header, table projected row header, table spanning cell [s2]
- Grid cells are the intersections of row and column boxes; a post-processing step turns the boxes into a logical table [s2] [s4]

## Key idea (≤5 lines)

- Treat all three table extraction tasks as plain object detection, with no task-specific components, losses or procedures [s2] [s3]
- Structure is encoded by physical overlap: rows × columns give cells, other classes group them [s2]
- Training boxes are dilated so adjacent rows and columns meet halfway, leaving no gaps [s2]
- At inference, conflicts between same-class parents are resolved, as in NMS but measured on child objects; rows and columns are then tightened around their text for scoring [s4]
- Trained on canonicalized PubTables-1M labels (see `concept/table-canonicalization`) [s5]

## Architecture and training (paper)

- ResNet-18 backbone pre-trained on ImageNet, first layers frozen; 6 encoder and 6 decoder layers [s2] [s3]
- 15 object queries for TD and 125 for TSR + FA [s3]
- 20 epochs, default DETR hyperparameters except learning-rate drop 1 and gamma 0.9; TSR + FA: initial learning rate 0.00005, no-object class weight 0.4 [s3]
- Learning rate chosen from 0.0002, 0.0001, 0.00005 after one epoch on the validation set [s3]

## Reported results

- Paper Table 3 and Table 4 (DETR rows): r-0692 to r-0714 [s5] [s7]
- Repository README, released checkpoints: r-0715 to r-0726 [s6] [s7]
- Paper Table 4, DETR-NC (trained on non-canonical labels): r-1502 to r-1531, merged by curator L-000208 [s5]
- GriTS paper Table 2, GriTS_Con after epochs 1-5, 10, 15 and 20 of the authors' own 20-epoch training run (not a released checkpoint), entire PubTables-1M test set: r-1895 to r-1902 [s8] [s7]
- Headline: PubTables-1M test, TD AP 0.966; TSR + FA AP 0.912; all tables AccCont 0.8138, GriTSTop 0.9845 [s5]

## Reproduced results

- PubTables-1M test, released v1.0 weights: detection r-0727 to r-0730; structure r-0731 to r-0749; TEDS / TEDS-S r-0750 to r-0755 [s7]
- GloSAT test, detection: zero-shot r-0249 to r-0251, fine-tuned r-0252 to r-0254 [s7]
- GloSAT test, structure, zero-shot: v1.0 r-0255 to r-0260, v1.1-All r-0261 to r-0266, v1.1-Pub r-0267 to r-0272, v1.1-Fin r-0273 to r-0278; fine-tuned from v1.1-All r-0279 to r-0284 [s7]

## Code / weights

- Code: https://github.com/microsoft/table-transformer, MIT licence; no code card yet (lead L-000148-1 proposed) [s6]
- Weights: `bsmock/tatr-pubtables1m-v1.0` (`pubtables1m_detection_detr_r18.pth`, `pubtables1m_structure_detr_r18.pth`); `bsmock/TATR-v1.1-Pub`, `-Fin`, `-All` (structure only) [s6]
- v1.1 structure weights were trained on PubTables-1M, FinTabNet.c, or both, per the README; their paper is arXiv 2303.00716 (not read here) [s6]

## Compute

- All paper experiments on one NVIDIA Tesla V100 GPU [s3]
- Each released checkpoint is 110 MB (README) [s6]
- Parameter count, GPU memory and speed: not stated in the paper [s3]
