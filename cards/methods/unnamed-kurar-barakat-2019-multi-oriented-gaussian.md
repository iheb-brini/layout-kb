---
id: method/unnamed-kurar-barakat-2019-multi-oriented-gaussian
type: method
title: "Multi-oriented Gaussian text line extraction (Kurar Barakat et al. 2019, VML-MOC baseline)"
aliases: ["Multi-oriented Gaussian", "multi-oriented Gaussian based method"]
blocks: [B3, B7]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2101.07542v1   # s1
    where: "paper/arxiv-2101.07542: Abstract, PDF p. 1; Sec. I last paragraph, PDF p. 1"
  - url: https://arxiv.org/pdf/2101.07542v1   # s2
    where: "Sec. IV 'Method' A-D, Eqs. 1-4, PDF pp. 3-4; Figs. 5-7"
  - url: https://arxiv.org/pdf/2101.07542v1   # s3
    where: "Sec. VI and Table I, PDF p. 5"
  - url: https://arxiv.org/pdf/2101.07542v1   # s4
    where: "Sec. III 'VML-MOC dataset' (images binarised), PDF p. 2; References [12], PDF p. 6 (added by curator L-000454)"
links: [paper/arxiv-2101.07542, dataset/vml-moc, metric/pixel-iou, metric/line-iou]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A method with no training step (Sec. IV) that segments handwritten text lines skewed or curved in any orientation, evaluated as the baseline of VML-MOC. [s1] [s2]
- It was first proposed as part of a framework for simplifying the reading of historical manuscripts (Asi et al., ICDAR 2015, ref. [12]). [s1] [s4]

## Paradigm
- rule-based (filtering, binarization, graph optimisation; no training). [s2]

## Inputs / outputs
- Input: document image; Sec. IV does not say it must be binarised, but the VML-MOC images it was run on are. Output: per-pixel text line labels (connected components assigned to lines). [s2] [s4]

## Key idea (≤5 lines)
- Convolve with second-derivative anisotropic Gaussians over all orientations in [0°, 180°] and scales from component heights; keep each pixel's maximum response; Niblack-binarise to blob lines. [s2]
- Classify blob lines by fit of 20-knot linear splines; split invalid ones at skeleton bifurcations and drop false ligatures by energy minimization with orientation label costs (γ = 50). [s2]
- Merge broken blob lines with a minimum spanning tree weighted by local linearity; assign connected components to blob lines by energy minimization with data, smoothness and label costs. [s2]

## Reported results
- VML-MOC test: mean pixel IU 80.96%, mean line IU 60.99% (Table I); rows r-1949, r-1950 in `results/results.csv`. [s3]

## Code / weights
- None linked in the paper. [s2]

## Compute
- Not stated. [s2]

## Open questions
- Curator check (L-000454, 2026-12-19): "learning-free" and "binarised input" were not stated in s1/s2 and are rephrased to what Sec. III-IV show; the ref. [12] details needed the reference list (s4 added). Every Key-idea line held against Sec. IV. Left `found` for a re-check.
