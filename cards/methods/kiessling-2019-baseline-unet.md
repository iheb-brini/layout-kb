---
id: method/kiessling-2019-baseline-unet
type: method
title: "BADAM baseline system (Kiessling et al. 2019, ResNet-34 U-Net baseline labeller)"
aliases: ["BADAM baseline system", "Kiessling 2019 baseline U-Net"]
blocks: [B3]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/1907.04041   # s1
    where: "paper/arxiv-1907.04041, Sec. 3 'Method' and 3.1 'Pixel Labeling', PDF pp. 3-4; Fig. 3 and caption, PDF p. 3"
  - url: https://arxiv.org/pdf/1907.04041   # s2
    where: "Sec. 3.2 'Baseline Estimation' and 3.3 'Line extraction', PDF pp. 4-5"
  - url: https://arxiv.org/pdf/1907.04041   # s3
    where: "Sec. 4 'Evaluation' and Table 1, PDF p. 5"
links: [paper/arxiv-1907.04041, dataset/badam, dataset/read-bad, metric/cbad-f-value, method/kraken-blla]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- The baseline-detection and line-extraction system proposed with the BADAM dataset in `paper/arxiv-1907.04041`. [s1]
- Two stages: pixel-level classification of baselines, then a "script- and layout-agnostic" post-processing that vectorizes baselines. [s1]
- Baselines are then used to cut rectified line images for an HTR recogniser. [s1] [s2]

## Paradigm
- other: semantic segmentation (one-channel baseline heatmap) followed by rule-based vectorization. [s1] [s2]

## Inputs / outputs
- Input: whole colour page image, scaled to 1200 px on the shortest edge. [s1]
- Output: baseline polylines; then rectified rectangular line images. [s2]

## Key idea (≤5 lines)
- Modified U-Net: first 3 blocks of an ImageNet-pretrained ResNet-34 (kept fixed) as encoder, 4 3×3 convolution / transposed-convolution blocks as decoder, group norm G = 32, dropout 0.1, 1×1 convolution + sigmoid. [s1]
- Trained with Adam (α 10^-4, β1 0.9, β2 0.999, weight decay 10^-6), early stopping on binarized validation F1. [s1]
- Heatmap: Gaussian smoothing σ 1.5, hysteresis threshold 0.3 / 0.5, skeletonization; baseline = path of maximum graph diameter on the skeleton, simplified with Douglas-Peucker. [s2]
- Line images: polyline segments projected onto a straight baseline; line height from Sauvola-binarized connected components under each baseline. [s2]

## Reported results
- BADAM 80-page test set: P 0.941, R 0.901, F 0.924; cBAD 2017 Simple Track: P 0.944, R 0.966, F 0.954 (rows in `results/inbox/L-000173.csv`). [s3]

## Code / weights
- None found: the paper prints no code or weights URL. [s1] [s3]

## Compute
- Not stated in the paper. [s1] [s3]
