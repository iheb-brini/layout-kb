---
id: method/textbite-gnn
type: method
title: TextBite GNN baseline (YOLOv11 detection + graph neural network region merging)
aliases: ["GNN", "YOLOv11 combined with a graph neural network", "Joiner"]
blocks: [B4, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2503.16664v1
    where: "s1. arXiv v1 PDF, read in full on 2026-11-28: Sec. 4 p. 10; Sec. 4.1 pp. 10-11; Table 2 p. 11; Sec. 4.2 pp. 11-12; Figure 6 p. 12; Sec. 4.4 p. 13; Table 4 p. 14; Sec. 5 p. 14."
  - url: https://github.com/DCGM/textbite-dataset/blob/a23598355ee67ab91f45814f6a2761fc9ea5501e/baselines/gnn.py
    where: "s2. baselines/gnn.py at commit a235983 (123 lines): lines 12-21 (imports), line 24 (CZERT_PATH), lines 27-43 (arguments). Fetched 2026-11-28, read only, not run."
  - url: https://zenodo.org/records/15113923
    where: "s3. Zenodo record page, version 1.0.1: Files box (models.zip, 77.3 MB, md5 1db7273cde93395123498d6f58e30a58), Rights box (Creative Commons Attribution 4.0 International). Fetched 2026-11-28."
  - url: https://github.com/DCGM/textbite-dataset/tree/a23598355ee67ab91f45814f6a2761fc9ea5501e
    where: "s4. Repository file tree at commit a235983: top-level entries baselines/, data/, evaluation/, .gitignore, LICENSE, README.md; repository page sidebar licence 'MIT license'. Fetched 2026-11-28."
links: [paper/arxiv-2503.16664, dataset/textbite, metric/pixel-rand-index, method/yolov11, method/textbite-transformer, code/dcgm-textbite-dataset]
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)

- A two-stage baseline for logical page segmentation from `paper/arxiv-2503.16664`, listed as "GNN" in its Table 4 (p. 14) [s1]
- Stage 1: a YOLOv11 detector fine-tuned on TextBite finds text regions (Sec. 4.1, pp. 10-11) [s1]
- Stage 2: a graph neural network decides, for each pair of detected regions, whether they belong to the same segment; positive pairs are merged (Sec. 4.2, p. 11) [s1]
- Best of the paper's three baselines: Rand index 92.5 % on the TextBite test portion (Table 4, p. 14) [s1]

## Paradigm

- detection + graph: object detector followed by binary edge classification on a region graph (Sec. 4.2, p. 11) [s1]

## Inputs / outputs

- Input to stage 1: the page image (Sec. 4.1, p. 10) [s1]
- Input to stage 2: the detected boxes, turned into geometric features, and the text of each region, turned into an embedding by the CZERT masked language model (Sec. 4.2, pp. 11-12) [s1]
- The text therefore comes from OCR; the released script takes a folder of XML files next to the images (`--xml`, `--img`) and loads `PageLayout` from `pero_ocr` (lines 12 and 32-33) [s2]
- Output: segments, each a group of detected boxes (Sec. 4.1-4.2, p. 11) [s1]
- No reading order between or inside segments is output: the graph is undirected and edges only say "merge" or "do not merge" (Sec. 4.2, p. 11) [s1]

## Key idea (≤5 lines)

- Build a complete undirected graph with one node per detected region; label an edge positive when both regions are in the same annotated segment, not only when they are consecutive in the annotation (Sec. 4.2, p. 11) [s1]
- Features: 29 geometric node features (absolute and relative position); 12 edge features mixing geometry (distances between centres and closest edges) and text (cosine similarity of CZERT embeddings of the two regions) (Sec. 4.2, pp. 11-12) [s1]
- Features are Z-score normalised with training-set mean and standard deviation (Sec. 4.2, p. 12) [s1]
- Network: Linear, Dropout, then N blocks of graph layer, LayerNorm and GELU, then Linear (Figure 6, p. 12); best model uses the Residual Gated Graph Convolution operator, 3 graph layers and dimensionality 512 (Sec. 4.2, p. 12) [s1]
- An edge is classified by comparing the cosine similarity of the two updated node representations with a threshold (Sec. 4.2, p. 11) [s1]

## Reported results

- TextBite test portion (964 pages), Rand index 92.5 %, 95 % CI [91.6, 93.3] (Table 4, p. 14; Sec. 4.2, p. 12); row in `results/inbox/L-000029.csv` [s1]
- The same interval with three decimals: [91.583, 93.291] (Sec. 4.4, p. 13) [s1]
- Detector feeding it: YOLOv11 small at resolution 1,200, mAP50 92.0 and mAP50-95 72.2 (Table 2 and Sec. 4.1, p. 11); rows in `results/inbox/L-000029.csv` [s1]
- No validation score of the GNN and no ablation of its features are reported (Sec. 4.2, pp. 11-12) [s1]

## Code / weights

- Inference script: `baselines/gnn.py` in https://github.com/DCGM/textbite-dataset; repository licence shown as MIT [s2] [s4]
- The script imports `textbite.models.joiner`, `textbite.models.yolo` and `textbite.models.utils`; the repository tree at commit a235983 has no `textbite` package at top level (script lines 17-21) [s2] [s4]
- Script arguments: YOLO weights, GNN ("Joiner") weights, a node normalizer file, a CZERT path (default `UWB-AIR/Czert-B-base-cased`) and a classification threshold (lines 24 and 36-41) [s2]
- Weights: `models.zip` (77.3 MB) in Zenodo record 15113923, record licence Creative Commons Attribution 4.0 International; the content of the archive was not opened [s3]
- No code card yet; see proposed lead `leads/inbox/L-000029-2.json` [s4]

## Compute

- Parameters, GPU memory, training time and inference speed are not stated (Sec. 4.2, pp. 11-12) [s1]
- Training settings stated: batch size 16, AdamW, learning rate 1e-3 (Sec. 4.2, p. 12) [s1]
- Training data: 6,400 TextBite development images; validation 1,000 images (Sec. 4, p. 10) [s1]

## Open questions

- The value of the classification threshold and how it was chosen are not stated in the paper; the script requires it as an argument (Sec. 4.2, p. 11; script line 41) [s1] [s2]
- Whether the GNN is trained on detected boxes or on annotated boxes is not stated (Sec. 4.2, pp. 11-12) [s1]
- Which OCR output supplies the region text at test time is not stated in the paper (Sec. 4.2, p. 12) [s1]
