---
id: paper/arxiv-2305.08719
type: paper
title: "M6Doc: A Large-Scale Multi-Format, Multi-Type, Multi-Layout, Multi-Language, Multi-Annotation Category Dataset for Modern Document Layout Analysis"
aliases: ["M6Doc", "M^6Doc", "doi:10.1109/CVPR52729.2023.01453"]
blocks: [B1, B2]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2305.08719v2
    where: "s1 - arXiv API record (export.arxiv.org/api/query?id_list=2305.08719), read 2026-12-19: title, nine authors, published 2023-05-15, v2 updated 2023-05-21, comment 'Accepted by CVPR 2023'"
  - url: https://arxiv.org/pdf/2305.08719v2
    where: "s2 - PDF v2, 21 pages (main paper pp. 1-10, supplementary pp. 11-21), sha256 89852b0aad66357cda41cf4fed4da35d3228de105b8fd813a5bb7fa1062d9097. Abstract p. 1; Sec. 1 p. 2; Table 1 p. 3; Sec. 3 pp. 3-4; Table 2 p. 4; Sec. 4 pp. 4-5; Sec. 5 and Fig. 2 p. 5; Sec. 6.1-6.4 pp. 5-7; Table 3 p. 7; Tables 4-5, Sec. 6.5-6.6, Sec. 7 p. 8; Supp. A-D p. 11; Supp. Tables 1-4 p. 12; Supp. Tables 5-9 p. 13; Supp. Table 10 p. 14; Supp. Tables 11-19 pp. 14-17; Supp. Tables 20-28 pp. 19-21"
  - url: https://api.crossref.org/works/10.1109/CVPR52729.2023.01453
    where: "s3 - Crossref record, read 2026-12-19: container '2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)', pages 15138-15147, issued 2023-06"
  - url: https://github.com/HCIILAB/M6Doc/blob/0f846733aac570bb42c1fc1b13eb3acd1239cf61/README.md
    where: "s4 - official dataset README at commit 0f84673 (2026-09-14): download table lines 17-21, access request lines 62-79, licence lines 83-84, directory format lines 127-141; no code or model link in the file"
  - url: https://api.github.com/search/repositories?q=TransDLANet
    where: "s5 - GitHub repository search for 'TransDLANet', 2026-12-19: total_count 0"
links: [dataset/m6doc, method/transdlanet, method/istr, dataset/doclaynet, dataset/publaynet, dataset/docbank, metric/coco-map, metric/coco-ap50]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Authors: Hiuyi Cheng, Peirong Zhang, Sihang Wu, Jiaxin Zhang, Qiyuan Zhu, Zecheng Xie, Jing Li, Kai Ding, Lianwen Jin; arXiv v2 dated 2023-05-21, "Accepted by CVPR 2023". [s1]
- Published in CVPR 2023, pp. 15138-15147, DOI 10.1109/CVPR52729.2023.01453. [s3]
- Introduces `dataset/m6doc`: 9,080 manually annotated pages, 74 layout labels, 237,116 instances, PDF / scanned / photographed pages in Chinese and English (Abstract p. 1; Table 1 p. 3). [s2]
- Also proposes `method/transdlanet`, a query-based instance-segmentation model built on ISTR, reported at 64.5 box mAP on M6Doc (Abstract p. 1; Table 3 p. 7). [s2]

## Task(s) addressed
- B1: a new layout dataset with a fine-grained logical label set and a baseline benchmark (Sec. 1 p. 2; Sec. 6.4 pp. 6-7). [s2]
- B2: region detection and instance segmentation of layout elements; boxes and masks are both evaluated (Table 3 p. 7). [s2]

## Method
- `method/transdlanet`: ResNet + FPN backbone, RoIAlign on query boxes, a Transformer encoder without positional encoding over the query embeddings, a dynamic decoder that fuses RoI and image features, three shared-parameter MLP heads for class, box and mask, repeated for K refinement iterations (Sec. 5 p. 5; Fig. 2 p. 5). [s2]
- It "closely follows the framework of ISTR" and differs by an "adaptive element matching mechanism" meant to improve recall (Sec. 5 p. 5). [s2]
- Training: ResNet-101 pretrained on ImageNet, AdamW, base learning rate 2e-5, 500 epochs, learning rate 2e-6 and 2e-7 at 50% and 75% of training, random crop, shortest side 704-896 px, longest side at most 1333 px (Sec. 6.2 p. 6). [s2]
- Baselines (RetinaNet, YOLOv3, GFL, FCOS, FoveaBox, Faster R-CNN, Cascade R-CNN, Mask R-CNN, Cascade Mask R-CNN, Deformable DETR, ISTR; HTC, SCNet, QueryInst, SOLO, SOLOv2) were trained by the authors; anchor ratios for anchor-based models were widened to [0.0625, 0.125, 0.25, 0.5, 1.0, 2.0, 4.0, 8.0, 16.0] (Sec. 6.4 p. 6). [s2]
- Box-only methods are scored on segmentation with the box as mask; mask-only methods are scored on boxes with the minimum bounding rectangle (Sec. 6.4 p. 6). [s2]

## Datasets used
- `dataset/m6doc` (introduced here): train / validation / test in ratio 6:1:3, "different labels ... in equal proportions in the three sets" (Sec. 3 p. 4). Table 3 does not name the split it reports on (p. 7). [s2]
- `dataset/doclaynet` and `dataset/publaynet`: TransDLANet trained and evaluated on each; split not named (Sec. 6.5 p. 8; Tables 4-5 p. 8). [s2]
- `dataset/docbank`: used only for cross-dataset tests on common labels (Supp. Sec. C p. 11; Supp. Table 4 p. 12). [s2]
- Detailed facts on M6Doc are on the dataset card `dataset/m6doc`. [s2]

## Reported results
- 73 rows written to `results/inbox/L-000169.csv`; values are percent, as printed. [s2]
- Table 3 (p. 7), M6Doc, box mAP: RetinaNet 21.4, YOLOv3 59.8, GFL 34.7, FCOS 40.6, FoveaBox 45.1, Faster R-CNN 49.0, Cascade R-CNN 54.1, Mask R-CNN 40.1, Cascade Mask R-CNN 54.4, HTC 58.2, SCNet 56.1, SOLO 38.7, SOLOv2 46.8, Deformable DETR 57.2, QueryInst 51.0, ISTR 62.7, TransDLANet 64.5. YOLOv3 uses DarkNet-53, all others ResNet-101. [s2]
- Table 3 also gives AP50 (in the inbox), AP75, recall and mask mAP / AP50 / AP75 (not taken: no metric card for them). TransDLANet: AP75 72.7, recall 74.9, mask mAP 63.8. [s2]
- Table 4 (p. 8), DocLayNet mAP: Faster R-CNN R101 73.4, Mask R-CNN R50 72.4, Mask R-CNN R101 73.5, YOLOv5 v5x6 76.8, TransDLANet R101 72.3. [s2]
- Table 5 (p. 8), PubLayNet mAP: Faster R-CNN X101 90.2, Mask R-CNN X101 91.0, VSR X101 95.7, TransDLANet R101 94.5. [s2]
- Supp. Table 10 (p. 14), TransDLANet trained and tested per subset, box mAP: scientific article 59.7, magazine ch 50.2, magazine en 68.2, note 44.1, newspaper ch 59.4, newspaper en 64.0, test paper 60.7, textbook 51.7, book 28.3. [s2]
- Supp. Tables 4-6 (pp. 12-13), cross-dataset on common labels, mAP@0.5-0.95: trained on M6Doc and tested on DocBank 40.81, PubLayNet 62.94, DocLayNet 13.45; trained on DocBank / PubLayNet / DocLayNet and tested on M6Doc 15.32 / 12.43 / 16.20. [s2]
- Supp. Table 9 (p. 13), ablation, box mAP: without Transformer encoder 47.8, without dynamic decoder 52.8, without shared MLP 64.2, full 64.5 (not written to the inbox). [s2]
- The paper says mAP scores cannot be compared directly across datasets because of label inconsistency (Sec. 6.3 p. 6). [s2]

## Code and weights
- Dataset: GitHub `HCIILAB/M6Doc` and Hugging Face `hiuyi/M6Doc`; details on `dataset/m6doc`. [s4]
- TransDLANet: no code or weights found. The dataset README links none, and a GitHub search for "TransDLANet" returned 0 repositories. [s4] [s5]

## Limitations stated by authors
- Existing models and TransDLANet fail on handwritten notes and on strongly distorted real-world pages (Sec. 6.6 p. 8). [s2]
- Densely packed or skewed instances are missed; the model converges slowly and its recall needs to improve (Sec. 6.6 p. 8). [s2]
- On DocLayNet, TransDLANet scores below the other models; the authors blame the fixed number of queries (Sec. 6.5 p. 8). [s2]
- Annotators interpreted ambiguous cases differently (table vs paragraph, figures with sub-figures, list item vs body text) (Sec. 4 p. 5). [s2]
- Rare classes are poorly learned because of class imbalance (Supp. Sec. F p. 15). [s2]

## Leads raised
- `leads/inbox/L-000169-1.json`: `download_dataset` for `dataset/m6doc` (test zip is open; full zip needs an approved application). [s4]
- `leads/inbox/L-000169-2.json`: `chase_refs` for this paper (new benchmark). [s1]
- `leads/inbox/L-000169-3.json`: `read_paper` for ISTR, the base of TransDLANet (cited as arXiv:2105.00637 in ref. [10]/[11], p. 9). [s2]
