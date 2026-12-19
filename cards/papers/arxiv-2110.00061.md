---
id: paper/arxiv-2110.00061
type: paper
title: "PubTables-1M: Towards comprehensive table extraction from unstructured documents"
aliases: ["PubTables-1M paper", "Table Transformer paper", "TATR paper", "Smock et al. 2022 (CVPR)"]
blocks: [B5]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s1: arXiv record (export.arxiv.org/api/query?id_list=2110.00061): title, authors Brandon Smock, Rohith Pesala, Robin Abraham; v1 published 2021-09-30, v3 updated 2021-11-18; PDF p. 1 header (Microsoft, Redmond, WA). Read 2026-12-19"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s2: Abstract and Sec. 1 'Introduction', pp. 1-3 (list of contributions, pp. 2-3)"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s3: Sec. 2 'Related Work', pp. 3-4, and Table 1, p. 4"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s4: Sec. 3 'PubTables-1M' (Alignment, Completion), p. 4"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s5: Sec. 3 'Canonicalization', Algorithm 1, p. 5; 'Limitations', p. 6"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s6: Sec. 3 'Quality control' and 'Dataset statistics and splits', p. 6; Table 2, p. 6"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s7: Sec. 4 'Proposed Model', pp. 6-7, and Figure 4, p. 7; last sentence of Sec. 3, p. 7 (multi-page tables out of scope; location added by curator L-000208)"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s8: Sec. 5 'Experiments', pp. 7-8; Table 3, p. 7; Table 4, p. 8; Eq. (1), p. 7"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s9: Sec. 6 'Conclusion' and Sec. 7 'Future Work', p. 8"
  - url: https://arxiv.org/abs/2110.00061v3
    where: "s10: Appendix 9.1 'Training Details', pp. 9-10; 9.2 'Inference' and 9.3 'Scoring', p. 10"
  - url: https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/README.md
    where: "s11: README at commit 16d124f (2023-09-07): title 'Table Transformer (TATR)', lines 1-33 (first proposed in this paper; CVPR 2022 acceptance in News 03/03/2022), 'Pre-trained Model Weights' table. Repo licence MIT (GitHub API). Read 2026-12-19"
links: [method/table-transformer, dataset/pubtables-1m, concept/table-canonicalization, metric/grits-top, metric/grits-con, metric/grits-loc, metric/acc-con, metric/adj-con, metric/coco-map, metric/coco-ap50, metric/coco-ap75, metric/coco-ar, method/faster-rcnn]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)

- Introduces PubTables-1M, about 948K tables from PubMed Central Open Access articles, for table detection (TD), structure recognition (TSR) and functional analysis (FA) [s2] [s3]
- Introduces a canonicalization procedure that merges oversegmented header cells, and automatic quality-control filters [s2] [s5] [s6]
- Applies DETR (ResNet-18) to TD, and jointly to TSR + FA as object detection with six classes; the repository calls this model Table Transformer (TATR) [s7] [s11]
- Reports DETR above Faster R-CNN on all Table 3 and Table 4 test metrics for canonical data, and training on canonical data above training on non-canonical data [s8]
- Accepted at CVPR 2022 according to the repository README; this card reads arXiv v3 [s1] [s11]

## Task(s) addressed

- B5 tables: table detection on page images, table structure recognition, and functional analysis (column header, projected row header) [s2] [s7]

## Method

- `method/table-transformer`: DETR with ResNet-18, 6 encoder and 6 decoder layers; 15 queries for TD, 125 for TSR + FA [s7] [s10]
- TD classes: `table`, `table rotated` (tables rotated 90° counterclockwise) [s7]
- TSR + FA classes: table, table column, table row, table column header, table projected row header, table spanning cell; trained with dilated boxes [s7]
- Inference adds a conflict-resolution step and converts objects to a logical table; for scoring, rows and columns are tightened around their text [s10]
- Baseline: `method/faster-rcnn`, ResNet-18 (no card yet) [s7]
- `concept/table-canonicalization`: Algorithm 1, merging oversegmented header cells [s5]

## Datasets used

- `dataset/pubtables-1m`: random 80/10/10 split at document level; TSR 758,849 / 94,959 / 93,834 tables (train / val / test); TD 460,589 / 57,591 / 57,125 pages [s6]
- All reported numbers are on the PubTables-1M test split [s8]
- Table 2 compares projected-row-header oversegmentation across SciTSR, PubTabNet, FinTabNet and PubTables-1M; no models are trained on those sets [s6]

## Reported results

- Rows already in `results/results.csv` with source arXiv v3: r-0692 to r-0699 (Table 3, DETR rows) and r-0700 to r-0714 (Table 4, Canonical test data, DETR rows) [s8]
- Rows merged by curator L-000208: r-1494 to r-1501 (Table 3, Faster R-CNN, 8); r-1502 to r-1531 (Table 4, DETR-NC on non-canonical and on canonical test data, 30); r-1532 to r-1546 (Table 4, Faster R-CNN, 15) [s8]
- Table 3, DETR: TD AP 0.966, AP50 0.995, AP75 0.988, AR 0.981; TSR + FA AP 0.912, AP50 0.971, AP75 0.948, AR 0.942 [s8]
- Table 3, Faster R-CNN: TD AP 0.825, AP50 0.985; TSR + FA AP 0.722, AP50 0.815 [s8]
- Table 4, all tables, canonical test data: AccCont DETR 0.8138, DETR-NC 0.5851, Faster R-CNN 0.1039; GriTSTop DETR 0.9845 [s8]
- Table 4, complex tables: AccCont DETR 0.6944 (canonical) vs DETR-NC 0.5360 (non-canonical training and test) [s8]
- Note added 2026-12-19 (scout, L-000192): this paper is the primary source of AccCont, "the percentage of tables whose text content matches the ground truth exactly for every cell" (Sec. 5, p. 7); metric card `metric/acc-con` [s8]

## Code and weights

- Code: https://github.com/microsoft/table-transformer (named in the abstract; licence MIT per GitHub API) [s2] [s11]
- Weights: HF `bsmock/tatr-pubtables1m-v1.0` (detection and structure, DETR R18), and TATR-v1.1-Pub, -Fin, -All (structure) listed in the README [s11]
- No code card yet; `check_code` lead proposed (L-000148-1) [s11]

## Limitations stated by authors

- Algorithm 1 is designed for PMCOA annotations; other datasets may need more assumptions [s5]
- Canonicalization does not guarantee mistake-free annotations [s5]
- Full row-header inference is out of scope; only projected row headers and first-column cells are inferred [s5]
- Tables spanning several pages are out of scope [s7]
- Future work: other domains such as financial documents, and row-header annotation [s9]

## Leads raised

- L-000148-1: `check_code` code/microsoft-table-transformer [s11]
- L-000148-2: `read_paper` arXiv 2303.00716 "Aligning benchmark datasets for table structure recognition" (TATR-v1.1 weights) [s11]
- L-000148-3: `read_paper` arXiv 1908.04729 "Complicated Table Structure Recognition" (SciTSR, ref. [3]) [s3]
- L-000148-4: `read_paper` arXiv 2005.12872 "End-to-End Object Detection with Transformers" (DETR, ref. [2]) [s7]
- L-000148-5: `chase_refs` paper/arxiv-2110.00061 (B5 seed and benchmark) [s2]
