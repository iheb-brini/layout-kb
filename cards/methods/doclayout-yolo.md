---
id: method/doclayout-yolo
type: method
title: DocLayout-YOLO
aliases: []
blocks: [B2]
status: verified
scope: in
sources:
  - url: https://arxiv.org/pdf/2610.28171v1
    where: "s1: PDF v1, 35 pages; section, table and page given on each line (abstract page: https://arxiv.org/abs/2610.28171v1)"
  - url: https://github.com/opendatalab/DocLayout-YOLO/tree/release-v2
    where: "s2: README.md, LICENSE and NOTICE on branch release-v2, head commit aa34757 (2026-10-21); read 2026-11-28"
  - url: https://huggingface.co/juliozhao/DocLayout-YOLO
    where: "s3: model card README front matter (license: unknown) and file list; read 2026-11-28"
  - url: https://arxiv.org/abs/2410.12628
    where: "s4: arXiv abstract page of the 2024 paper (title, authors, v1 16 Oct 2024, abstract)"
links:
  - paper/arxiv-2610.28171
  - paper/arxiv-2410.12628
  - dataset/meshlayout-1m
  - code/opendatalab-doclayout-yolo
  - method/yolov12
  - dataset/docbank
  - dataset/d4la
  - dataset/m6doc
  - dataset/hjdataset
  - dataset/prima-lad
  - dataset/publaynet
  - dataset/doclaynet
  - dataset/indicdlp
  - metric/coco-map
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Everything below describes the 2026 version (paper/arxiv-2610.28171, repository branch `release-v2`). The 2024 version (paper/arxiv-2410.12628) has not been carded yet; see "Notes". [s1]

## What it is (≤5 lines)
- A real-time, visual-only document layout detector in five sizes (N/S/M/L/X), built on YOLOv12 (Sec. 5.1 "Implementation Details", p. 6; Table 2, p. 6). [s1]
- Two additions over YOLOv12: Page-Axis Layout Attention (PALA) in place of Area Attention, and pre-training on the synthetic MeshLayout-1M set (Sec. 1 contributions, p. 2). [s1]
- Authors: Zhiyuan Zhao, Hengrui Kang, Guang Liang, Bin Wang, Conghui He, Shanghai AI Laboratory (title block, p. 1). [s1]

## Paradigm
- detection (single-stage YOLO-family detector with attention blocks) (Sec. 5.1, p. 6; App. A "Architecture Details", p. 16). [s1]

## Inputs / outputs
- Input: page image only; no OCR boxes or text features at inference (Sec. 5.3, p. 7; Table 3 modality columns, p. 7). [s1]
- Input resolution in all reported experiments: 1600 x 1600 (Sec. 5.1, p. 6; Table S1, p. 15). [s1]
- Output: axis-aligned bounding boxes with class labels, scored by mAP50:95 (Table 2 caption, p. 6). [s1]
- Class set is the fine-tuning benchmark's own (for example 74 categories on M6Doc, 11 on PRIMA-LAD) (Table S2, p. 17). [s1]

## Key idea (≤5 lines)
- PALA: for each query token, attend along its full feature-map column and its full row in two parallel branches with separate softmax normalisation, then sum both with a 5x5 depth-wise-conv positional term and project (Sec. 4, Eq. 1-3, p. 4-5). [s1]
- Stated cost O(BHW(H+W)C), between global attention O(BH^2W^2C) and Area Attention O(BH^2W^2C/A) (Sec. 4, Eq. 4, p. 5). [s1]
- Everything else in YOLOv12 is unchanged: R-ELAN aggregation, number and placement of attention blocks, projections, positional branch, MLP, normalisation (App. A "Architecture Details", p. 16). [s1]
- Pre-training data come from Mesh-candidate BestFit, a page synthesiser that fills a mesh of free regions with best-fitting DocBank element crops, described as following "principles of 2D Bin-packing" (Sec. 1, p. 2; Sec. 3.2, p. 4; App. E, p. 27-28). [s1]
- FlashAttention is integrated into PALA in the main models (Sec. 5.1, p. 6); it is disabled in the attention comparison of Table 7 (Sec. 5.4 "Page-Axis Layout Attention", p. 9). [s1]

## Reported results
- Rows for this method from arXiv 2610.28171 are `results/results.csv` r-0029..r-0036 (8 rows, kind `reported`). [s1]
- Covered there: X size on D4LA, M6Doc, HJDataset, PRIMA-LAD (Table 2, p. 6; Table 3, p. 7), L size on PRIMA-LAD (Table 2, p. 6), X size on PubLayNet, DocLayNet, IndicDLP (Table S4, p. 19). [s1]
- Per-size, ablation and robustness tables are listed, not transcribed, in paper/arxiv-2610.28171 under "Reported results". [s1]

## Code / weights
- code/opendatalab-doclayout-yolo (card not yet written; `check_code` lead L-000015-2 accepted by curator L-000212): https://github.com/opendatalab/DocLayout-YOLO/tree/release-v2, licence GNU AGPL v3.0 (README "License", LICENSE). [s2]
- The code is a modified Ultralytics source tree that keeps the `ultralytics` Python namespace (NOTICE; README "Acknowledgement"). [s2]
- Model config named in the README training command: `ultralytics/cfg/models/v12/yolov12-doclayout.yaml` (README "Training"). [s2]
- Weights: https://huggingface.co/juliozhao/DocLayout-YOLO, with pre-training checkpoints for N/S/M/L/X and fine-tuned checkpoints for D4LA, M6Doc, HJDataset and PRIMA-LAD in each size (file list). [s3]
- Weights licence: `license: unknown` on the model card; rule 7.5 applies before any download. [s3]

## Compute
Values from Table 2 (p. 6): FLOPs at 1600 x 1600 input; latency is TensorRT FP16 on one NVIDIA H200 GPU, batch size 1. [s1]

| Size | FLOPs (G) | Params (M) | Latency FP16 (ms) | Source |
| --- | --- | --- | --- | --- |
| N | 30.2 | 2.2 | 1.5 | Table 2, p. 6 [s1] |
| S | 114.8 | 8.8 | 2.0 | Table 2, p. 6 [s1] |
| M | 377.1 | 19.7 | 3.1 | Table 2, p. 6 [s1] |
| L | 519.9 | 26.5 | 4.7 | Table 2, p. 6 [s1] |
| X | 1161.1 | 59.4 | 6.9 | Table 2, p. 6 [s1] |

- Parameter and FLOP counts are identical to the same-size YOLOv12; the authors state that standard FLOPs profiling does not account for attention aggregation (Sec. 5.2, p. 6). [s1]
- TensorRT memory (batch 1) 0.30 / 0.35 / 0.49 / 0.51 / 0.70 GiB and FP32 latency 3.6 / 6.7 / 14.0 / 20.7 / 37.9 ms for N/S/M/L/X (Table 8, p. 9). [s1]
- Latency protocol: TensorRT 10.16.1.11, static input 1x3x1600x1600, 30 warm-up iterations, at least 5,000 iterations and 60 s, excluding data transfer, pre-processing, decoding and NMS (App. A "TensorRT Details", p. 16). [s1]
- Training: 8 H200 GPUs, global batch 64, 50 pre-training epochs on MeshLayout-1M plus 500 fine-tuning epochs per benchmark; GPU-hours are not stated (App. A, Table S1, p. 15). [s1]
- The README "Main Results" table gives different values for the M size (23.7 M params, 189.8 G FLOPs, 2.8 ms) than Table 2 of the paper; unresolved. [s2]

## Notes (2026-11-28, scout, L-000015)
- Slug choice: `method/doclayout-yolo` is used for the whole method line because the 2026 paper keeps the name, four of its five authors wrote the 2024 paper, and it is released in the same repository. [s1] [s4]
- The 2026 paper does not cite arXiv 2410.12628 and does not call itself a second version; the only "v2" label is the repository branch name `release-v2` (reference list, p. 10-13; Abstract, p. 1). [s1]
- The release-v2 README cites the 2024 paper (eprint 2410.12628) as its BibTeX entry (README "Citation"). [s2]
- The 2024 abstract describes a different module (Global-to-Local Controllable Receptive Module) and a different pre-training set (DocSynth-300K); architecture and numbers of the 2024 version must come from that paper, not from this card. [s4]
- For the curator: results differ by version, so section 6.1 may call for a separate slug for one of the two versions once paper/arxiv-2410.12628 is carded; result rows from this lead carry "2026 version" in `conditions` so they can be re-pointed. [s1]
