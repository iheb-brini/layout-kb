---
id: method/connectivity-aware-unetpp
type: method
title: "UNet++ with connectivity-aware loss for few-shot text line segmentation (Sterzinger et al. 2025)"
aliases: ["Few-Shot Connectivity-Aware Text Line Segmentation", few-shot-tl-seg, acpr_few_shot_hist]
blocks: [B3]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2508.19162v1
    where: "s1. arXiv v1 (only version), PDF https://arxiv.org/pdf/2508.19162v1, 15 pages, read in full; HTML https://arxiv.org/html/2508.19162v1 used to check the four tables. Section, equation, table or figure and PDF page are given on each line."
  - url: https://github.com/RafaelSterzinger/few-shot-tl-seg
    where: "s2. Repository page reached by redirect from https://github.com/RafaelSterzinger/acpr_few_shot_hist (the URL printed in the paper): root file listing on branch main; README.md lines 1-44; requirements.txt lines 1-3; supervoxel_loss/loss.py lines 1-5. Fetched 2026-11-28."
  - url: results/results.csv
    where: "s3. This repository, results/results.csv read 2026-12-19 (curator L-000409): reported rows r-0168 to r-0174 (dataset/u-diads-tl) and r-0175 to r-0178 (dataset/diva-hisdb), method/connectivity-aware-unetpp"
links: [paper/arxiv-2508.19162, dataset/u-diads-tl, dataset/diva-hisdb, metric/pixel-iou, metric/line-iou, metric/detection-rate, metric/recognition-accuracy, metric/line-f-measure, metric/cbad-f-value, paper/arxiv-2501.01022, code/rafaelsterzinger-few-shot-tl-seg]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)

- A text line segmentation network for historical manuscripts: UNet++ with a ResNet34 encoder, trained on patches from three annotated pages per manuscript (Sec. 3.1, p. 4; Sec. 4.1, p. 7) [s1]
- Trained in two stages: Dice loss first, then fine-tuning with a connectivity-aware loss that penalises regions which change the number of connected components (Sec. 3.2, pp. 5-6) [s1]
- The paper gives the method no name; the slug of this card is descriptive, and the repository is called `few-shot-tl-seg` (title block, p. 1) [s1] [s2]
- Introduced in `paper/arxiv-2508.19162` by Sterzinger, Lin and Sablatnig, TU Wien (title block, p. 1) [s1]
- Evaluated on U-DIADS-TL (line masks) and, with an added post-processing step, on DIVA-HisDB baseline detection (Sec. 5.4, pp. 11-12) [s1]

## Paradigm

- other: semantic segmentation (encoder-decoder CNN producing a binary text line mask), with a topology-aware training loss (Sec. 3.1, p. 4; Sec. 3.2, p. 5) [s1]

## Inputs / outputs

- Input: page image only; no text, OCR or vector input (Sec. 3.1, p. 4) [s1]
- Training input: random 448 x 448 pixel crops of the high-resolution page, with random rotation between -5 and +5 degrees and random shear between -3 and +3 degrees (Sec. 3.1, p. 4) [s1]
- Inference: overlapping patches are predicted independently and stitched into a full-page prediction; each patch is weighted by a 2D Gaussian that emphasises its centre (Sec. 3.1, p. 4) [s1]
- Patch overlap or stride at inference is not stated (Sec. 3.1, p. 4) [s1]
- Output on U-DIADS-TL: a binary mask separating text lines from background; line instances are its connected components, as used by the Line IoU metric (Sec. 4.1, p. 7; Sec. 5.1, p. 8) [s1]
- Output on DIVA-HisDB: baselines, evaluated as polygonal chains; segments shorter than 50 pixels are removed and lines within 50 pixels and 15 degrees of each other are merged (Sec. 5.1, p. 9; Sec. 5.2, p. 9) [s1]
- How a baseline is derived from the network output is not described (Sec. 4.2, p. 8; Sec. 5.2, p. 9) [s1]
- DIVA-HisDB images are downsampled by a factor of three before use (Sec. 4.2, pp. 7-8) [s1]

## Key idea (≤5 lines)

- Loss as printed: L(y, y^) = (1 - alpha) L0(y, y^) + alpha [ (1 - beta) sum over C in N(y^-) of L0(y_C, y^_C) + beta sum over C in P(y^+) of L0(y_C, y^_C) ], taken from Grim et al. (ref. [12]) (Sec. 3.2, Eqs. 1-2, p. 5) [s1]
- With the inverted ground truth used here, N(y^-) holds false-positive regions that bridge two ground-truth lines (false merge) and P(y^+) holds false-negative regions that fragment a line (false split) (Sec. 3.2, pp. 5-6) [s1]
- L0 is the pixel-level objective, adapted by adding a Dice term: 1 - 2 sum(y_i y^_i) / (sum(y_i) + sum(y^_i)) + (10 / N) sum L(y_i, y^_i) (Sec. 3.2, Eq. 3, p. 6) [s1]
- Settings chosen: alpha = 1 and beta = 0, so only false merges are penalised by the structure term; the same beta was found best on DIVA-HisDB (Sec. 3.2, p. 6; Sec. 5.3 and Figure 5, p. 11) [s1]
- Few-shot recipe: a small encoder-decoder (UNet++, ResNet34 pre-trained on ImageNet) plus patch sampling from three pages, in place of whole-image training of larger models (Sec. 3.1, p. 4; Sec. 5.3, p. 10) [s1]

## Reported results

- Rows are r-0168 to r-0178 in `results/results.csv` (same order as the table below); the paper card `paper/arxiv-2508.19162` holds Tables 1-4 in full (Tables 1-4, pp. 9-12) [s1] [s3]

| Dataset | Condition | Metric | Value (%) | Location | Source |
| --- | --- | --- | --- | --- | --- |
| dataset/u-diads-tl | final tuned model, 3 training pages per manuscript, average of 3 manuscripts | Pixel IoU | 70.64 | Table 4, p. 12 | [s1] |
| dataset/u-diads-tl | same | Line IoU | 77.38 | Table 4, p. 12 | [s1] |
| dataset/u-diads-tl | same | DR | 73.90 | Table 4, p. 12 | [s1] |
| dataset/u-diads-tl | same | RA | 52.96 | Table 4, p. 12 | [s1] |
| dataset/u-diads-tl | same | F-Measure | 61.40 | Table 4, p. 12 | [s1] |
| dataset/u-diads-tl | before the connectivity loss ("+ Lighter Encoder") | Line IoU | 71.24 | Table 1, p. 9 | [s1] |
| dataset/u-diads-tl | with the connectivity loss, before tuning ("+ Connectivity Loss") | Line IoU | 75.17 | Table 1, p. 9 | [s1] |
| dataset/diva-hisdb | 3 pages, connectivity loss, post-processing; average of 3 manuscripts | baseline F1 | 95.58 | Table 3, p. 12 | [s1] |
| dataset/diva-hisdb | 3 pages, connectivity loss, no post-processing | baseline F1 | 89.79 | Table 3, p. 12 | [s1] |
| dataset/diva-hisdb | 3 pages, UNet++ without connectivity loss | baseline F1 | 87.65 | Table 3, p. 12 | [s1] |
| dataset/diva-hisdb | 20 pages, UNet++ without connectivity loss | baseline F1 | 95.40 | Table 3, p. 12 | [s1] |

- Comparison rows printed by the paper, not produced by this method: Zottin et al. baseline on U-DIADS-TL (Pixel IoU 49.0, Line IoU 44.3, DR 29.1, RA 17.7, FM 21.7) and ICDAR 2017 competition System-8 (98.22) and System-2 (97.68) on DIVA-HisDB with 20 training pages (Table 4 and Table 3, p. 12) [s1]
- On DIVA-HisDB the final 3-page row exceeds both competition systems on one manuscript of three (CB55: 99.00 vs 98.96 and 95.97) and is below both on CSG18, CSG863 and the average (Table 3, p. 12) [s1]
- U-DIADS-TL values are averages over at least three random seeds; DIVA-HisDB values come from the model with the highest validation performance (Sec. 5.2, p. 9) [s1]

## Code / weights

- `code/rafaelsterzinger-few-shot-tl-seg`: https://github.com/RafaelSterzinger/few-shot-tl-seg, reached by redirect from the URL in the paper's abstract (Abstract, p. 1) [s1] [s2]
- No licence file in the repository root and no licence statement in the README (root file listing; README.md lines 1-44) [s2]
- The repository includes the supervoxel loss code of Grim et al. in `supervoxel_loss/` (supervoxel_loss/loss.py lines 1-5) [s2]
- No released weights found in the README (README.md lines 1-44) [s2]
- Not run by this lead; the `check_code` proposal L-000028-1 is now queued as L-000230 (curator note 2026-12-19) [s2]

## Compute

- Parameter count: not stated; the paper calls the model "lightweight" and "small" without a number (Abstract, p. 1; Secs. 3-5, pp. 4-12) [s1]
- GPU type, GPU memory, training time and inference speed: not stated (Secs. 3-5, pp. 4-12) [s1]
- Training settings: AdamW, learning rate 3e-4, 100 epochs for training and for fine-tuning, batch size 8; early stopping after 10 "iterations" (training) or 30 "iterations" (fine-tuning) without validation improvement; model selection by validation mean IoU (Sec. 5.2, p. 9) [s1]
- The connectivity loss needs connected-component computation and matching, described as a "high computational cost"; for that reason it is applied only in the fine-tuning stage (Sec. 3.2, p. 6) [s1]
- No parameter count or cost is given for the compared systems either, so the paper contains no size comparison in numbers (Tables 1-4, pp. 9-12) [s1]
