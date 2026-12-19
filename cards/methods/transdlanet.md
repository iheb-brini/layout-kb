---
id: method/transdlanet
type: method
title: TransDLANet
aliases: ["TransDLANet", "TransDLANetm"]
blocks: [B2]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2305.08719v2
    where: "s1 - Cheng et al., M6Doc, CVPR 2023, arXiv PDF v2: Abstract p. 1; Sec. 1 p. 2; Sec. 5 and Fig. 2 p. 5; Sec. 6.2 p. 6; Table 3 p. 7; Tables 4-5, Sec. 6.5-6.6 p. 8; Supp. E and Tables 8-9 p. 13; Supp. Table 10 p. 14"
  - url: https://api.github.com/search/repositories?q=TransDLANet
    where: "s2 - GitHub repository search, 2026-12-19: total_count 0"
  - url: https://github.com/HCIILAB/M6Doc/blob/0f846733aac570bb42c1fc1b13eb3acd1239cf61/README.md
    where: "s3 - M6Doc README at commit 0f84673: no code or model link"
links: [paper/arxiv-2305.08719, method/istr, dataset/m6doc, dataset/doclaynet, dataset/publaynet, dataset/docbank, metric/coco-map, metric/coco-ap50]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- Transformer-based layout detector and instance segmenter proposed with the M6Doc dataset (Abstract p. 1; Sec. 5 p. 5). [s1]
- Built on ISTR; adds an "adaptive element matching mechanism" so query embeddings match ground truth better and recall improves (Sec. 5 p. 5). [s1]

## Paradigm
- Detection / instance segmentation, query-based (set of pre-defined query boxes refined iteratively) (Sec. 5 p. 5; Sec. 6.5 p. 8). [s1]

## Inputs / outputs
- Input: page image only; no text features are used (Sec. 6.5 p. 8). [s1]
- Output per instance: class confidence, bounding box and segmentation mask (Fig. 2 caption p. 5). [s1]

## Key idea (≤5 lines)
- CNN backbone (ResNet + FPN) and RoIAlign extract features for each query box (Sec. 5 p. 5; Fig. 2 p. 5). [s1]
- A standard Transformer encoder without positional encoding runs self-attention over the query embeddings (Sec. 5 p. 5). [s1]
- A dynamic decoder fuses query vectors with RoI features; three shared-parameter MLP heads decode class, box and mask; the loop runs K iterations (Sec. 5 p. 5). [s1]
- Mask embedding dimension 40 gave the best result of 20/40/60 (Supp. Table 8 p. 13). [s1]

## Reported results
- M6Doc, box mAP 64.5, AP50 82.7, AP75 72.7, recall 74.9; mask mAP 63.8 (Table 3 p. 7). [s1]
- DocLayNet mAP 72.3 (Table 4 p. 8); PubLayNet mAP 94.5 (Table 5 p. 8). [s1]
- Per-subset M6Doc scores in Supp. Table 10 (p. 14); all rows in `results/inbox/L-000169.csv`. [s1]
- Ablation, box mAP on M6Doc: without Transformer encoder 47.8, without dynamic decoder 52.8, without shared MLP 64.2 (Supp. Table 9 p. 13). [s1]
- No reproduced result: no code or weights were found to run (see Code / weights). [s2]

## Code / weights
- None found: the M6Doc README links no code, and a GitHub search for "TransDLANet" returned no repository. [s3] [s2]

## Compute
- Training: ResNet-101 (ImageNet-pretrained), AdamW, lr 2e-5, 500 epochs, input shortest side 704-896, longest side at most 1333 (Sec. 6.2 p. 6). [s1]
- Parameters, GPU type, GPU memory and speed: not stated. [s1]
- The authors say it "converges very slowly" (Sec. 6.6 p. 8). [s1]
