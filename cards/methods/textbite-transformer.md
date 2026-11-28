---
id: method/textbite-transformer
type: method
title: TextBite Transformer baseline (YOLOv11 detection + transformer relation prediction)
aliases: ["Transformer", "MultimodalLayoutTransformer"]
blocks: [B4, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2503.16664v1
    where: "s1. arXiv v1 PDF, read in full on 2026-11-28: Sec. 4 p. 10; Sec. 4.1 pp. 10-11; Table 2 p. 11; Sec. 4.3 pp. 12-13; Table 3 p. 13; Sec. 4.4 p. 13; Table 4 p. 14."
  - url: https://github.com/DCGM/textbite-dataset/blob/a23598355ee67ab91f45814f6a2761fc9ea5501e/baselines/transformer.py
    where: "s2. baselines/transformer.py at commit a235983 (167 lines): lines 12-22 (imports), lines 31-44 (arguments). Fetched 2026-11-28, read only, not run."
  - url: https://zenodo.org/records/15113923
    where: "s3. Zenodo record page, version 1.0.1: Files box (models.zip, 77.3 MB, md5 1db7273cde93395123498d6f58e30a58), Rights box (Creative Commons Attribution 4.0 International). Fetched 2026-11-28."
  - url: https://github.com/DCGM/textbite-dataset/tree/a23598355ee67ab91f45814f6a2761fc9ea5501e
    where: "s4. Repository file tree at commit a235983: top-level entries baselines/, data/, evaluation/, .gitignore, LICENSE, README.md; repository page sidebar licence 'MIT license'. Fetched 2026-11-28."
links: [paper/arxiv-2503.16664, dataset/textbite, metric/pixel-rand-index, method/yolov11, method/textbite-gnn, code/dcgm-textbite-dataset]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)

- A two-stage baseline for logical page segmentation from `paper/arxiv-2503.16664`, listed as "Transformer" in its Table 4 (p. 14) [s1]
- Stage 1: a YOLOv11 detector fine-tuned on TextBite finds text regions (Sec. 4.1, pp. 10-11) [s1]
- Stage 2: a transformer predicts, for each detected box, the one other box it is related to ("exclusive relation prediction"); the relations form chains that are grouped into segments (Sec. 4.3, p. 12) [s1]
- Rand index 86.9 % on the TextBite test portion, between the detector-only baseline (83.9) and the GNN baseline (92.5) (Table 4, p. 14) [s1]

## Paradigm

- detection + transformer relation prediction (Sec. 4.3, p. 12) [s1]

## Inputs / outputs

- Input to stage 1: the page image (Sec. 4.1, p. 10) [s1]
- Input to stage 2: the detected bounding boxes as queries, each encoded by a 2D sinusoidal positional embedding; optionally the page image resized to 1024 x 1024 (Sec. 4.3, pp. 12-13) [s1]
- No text input is described for this baseline (Sec. 4.3, pp. 12-13) [s1]
- Output: one relation per box, then chains of regions, then segments (Sec. 4.3, p. 12) [s1]

## Key idea (≤5 lines)

- Relation score between boxes i and j: s(i, j) = FC_a(o_i) · FC_b(o_j), where o_i are the model's output vectors and FC_a, FC_b are fully connected layers of dimensionality D; for box i the highest-scoring box j is taken as its relation (Sec. 4.3, p. 12) [s1]
- Basic form: a transformer encoder over the box queries (Sec. 4.3, p. 12) [s1]
- With images: a transformer decoder with parallel decoding; an image backbone (ResNet-18 or ResNet-50) processes the resized page and its features enter the decoder's cross-attention (Sec. 4.3, pp. 12-13) [s1]
- Training: cross-entropy loss on the relation scores (Sec. 4.3, p. 13) [s1]
- Final model chosen by the authors: frozen ResNet-18 image backbone (Sec. 4.3, p. 13) [s1]

## Reported results

- TextBite test portion (964 pages), final model: Rand index 86.9, 95 % CI [85.9, 88.0] (Table 4, p. 14; Sec. 4.3, p. 13); row in `results/inbox/L-000029.csv` [s1]
- TextBite validation set (1,000 images), Rand index and 95 % CI: no image backbone 86.5 [85.4, 87.5]; ResNet-18 not frozen 88.3 [87.3, 89.2]; ResNet-18 frozen 88.5 [87.5, 89.5]; ResNet-50 not frozen 87.5 [86.5, 88.5]; ResNet-50 frozen 88.9 [88.0, 89.8] (Table 3, p. 13); rows in `results/inbox/L-000029.csv` [s1]
- Authors' reading of Table 3: adding the image helps; backbone size and freezing make no significant difference (Sec. 4.3, p. 13) [s1]
- Detector feeding it: YOLOv11 small at resolution 1,200, mAP50 92.0 and mAP50-95 72.2 (Table 2 and Sec. 4.1, p. 11) [s1]

## Code / weights

- Inference script: `baselines/transformer.py` in https://github.com/DCGM/textbite-dataset; repository licence shown as MIT [s2] [s4]
- The script imports `textbite.models.yolo`, `textbite.bite` and `organizer.model` (class `MultimodalLayoutTransformer`); the repository tree at commit a235983 has no `textbite` or `organizer` package at top level (script lines 18-22) [s2] [s4]
- Script arguments: YOLO weights, transformer weights, a JSON model configuration, image folder, XML folder, output folder (lines 36-42) [s2]
- Weights: `models.zip` (77.3 MB) in Zenodo record 15113923, record licence Creative Commons Attribution 4.0 International; the content of the archive was not opened [s3]
- No code card yet; see proposed lead `leads/inbox/L-000029-2.json` [s4]

## Compute

- Parameters, GPU memory, training time and inference speed are not stated (Sec. 4.3, pp. 12-13) [s1]
- Model and training settings stated: 6 layers, hidden dimension 128, 2 attention heads, batch size 4, learning rate 2e-4, inputs padded to 80 tokens (Sec. 4.3, p. 13) [s1]
- Training data: 6,400 TextBite development images; validation 1,000 images (Sec. 4, p. 10) [s1]

## Open questions

- How a box with no related box (a one-box segment, or the end of a chain) is expressed is not described (Sec. 4.3, p. 12) [s1]
- What happens on pages with more than 80 detected boxes is not stated in the paper (Sec. 4.3, p. 13) [s1]
- The frozen ResNet-50 variant has the highest validation value (88.9) but the frozen ResNet-18 variant (88.5) was chosen; no test score is given for the other variants (Table 3 and Sec. 4.3, p. 13) [s1]
- Optimizer and number of epochs are not stated for this model (Sec. 4.3, p. 13) [s1]
