---
type: paper
key: sterzinger-2025-fewshot
title: "Few-Shot Connectivity-Aware Text Line Segmentation in Historical Documents"
authors: [Sterzinger, Lin, Sablatnig]
year: 2025
venue: arXiv
doi: ""
arxiv: "2508.19162"
topics: [layout_analysis, text_line]
introduces: []
uses_datasets: [u-diads-tl]
status: drafted
last_updated: 2026-07-05
---

# Sterzinger et al. (2025) — Few-Shot Connectivity-Aware TLS

## TL;DR
Proposes a lightweight UNet++ (EfficientNet-B4 backbone) trained with a topology-aware connectivity loss (centerline-Dice / clDice) on just 3 pages per manuscript, achieving a ~200% relative gain in Recognition Accuracy and ~75% in Line-IoU on U-DIADS-TL — matching or beating far larger FEST competition models.

## What it is / what it does
The paper's core argument is that pixel-wise losses (BCE, standard Dice) are **topology-blind**: a single misclassified pixel can split one line into two or merge two lines, while the loss barely moves. It swaps in **clDice**, which penalizes mismatches between the morphological skeletons of prediction and ground truth, directly enforcing line connectivity. Paired with a compact UNet++ trained on small patches from only three pages, this sets a new SOTA on the U-DIADS-TL few-shot benchmark — evidence that structural priors beat parameter scaling in low-data regimes.

## When to use / why it matters here
- The clearest demonstration that **few-shot + topology-aware loss** is a viable, cheap path — highly relevant to the project's manuscript-adaptation track and to noisy/degraded pages where merges/splits are common.

## How it connects
- Datasets: u-diads-tl (and parent u-diads-bib)
- Related: hookformer (the heavyweight FEST alternative it undercuts), arunet, unet
- Introduces/uses: clDice topology-aware loss

## Sources
- arXiv:2508.19162 — "Few-Shot Connectivity-Aware Text Line Segmentation in Historical Documents"
- Originally extracted from: `docs/deep-research-gemini/Historical Text Line Detection Research.md` §Few-Shot Learning Frontier
