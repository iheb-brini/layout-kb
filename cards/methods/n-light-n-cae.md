---
id: method/n-light-n-cae
type: method
title: N-light-N convolutional auto-encoder pixel classifier (DIVA-HisDB baseline)
aliases: ["N-light-N", "CAE baseline of DIVA-HisDB"]
blocks: [B3, B7]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20240326225829/https://diuf.unifr.ch/main/hisdoc/sites/diuf.unifr.ch.main.hisdoc/files/uploads/hisdoc2.0-publications/2016-icfhr-divahisdb.pdf   # s1
    where: "Simistira et al., ICFHR 2016 (paper/doi-10-1109-icfhr-2016-0093), Sec. V 'Layout analysis benchmark for DIVA-HisDB', PDF pp. 4-5; reference [7], PDF p. 6"
  - url: https://web.archive.org/web/20240326225829/https://diuf.unifr.ch/main/hisdoc/sites/diuf.unifr.ch.main.hisdoc/files/uploads/hisdoc2.0-publications/2016-icfhr-divahisdb.pdf   # s2
    where: "Same paper, Table III and the paragraph below it, PDF p. 5"
links: [paper/doi-10-1109-icfhr-2016-0093, dataset/diva-hisdb, metric/class-wise-pixel-accuracy]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- The layout-analysis baseline of the DIVA-HisDB paper, built with the N-light-N library of Seuret, Ingold and Liwicki (ref. [7], "N-light-N: a highly-adaptable Java library for document analysis with convolutional auto-encoders", ICFHR 2016). [s1]
- This card describes only the configuration used in the DIVA-HisDB paper; the N-light-N paper itself was not read (lead proposed). [s1]

## Paradigm
- Detection by pixel labelling: an unsupervised convolutional auto-encoder (CAE) learns features, then a classification layer labels pixels. [s1]

## Inputs / outputs
- Input: page image patches of 45x45 pixels, images down-scaled by a factor of 4. [s1]
- Output: one class per pixel among background, main text body, comments, decorations. [s1] [s2]

## Key idea (≤5 lines)
- CAE layers: 5x5 convolution stride 5 with 12 outputs; 3x3 stride 3 with 24 outputs; 3x3 stride 3 with 72 outputs. [s1]
- CAE training: learning rate 0.001 on 10^6 equally distributed, randomly selected training patches. [s1]
- The decoder is dropped and one classification layer (one neuron per class, untied weights) is added; trained up to 2·10^9 iterations at learning rate 0.001. [s1]

## Reported results
- DIVA-HisDB test set, average per-class pixel accuracy: CSG18 95.36 %, CSG863 96.98 %, CB55 94.31 % (rows in `results/inbox/L-000150.csv`). [s2]

## Code / weights
- No code link or weights are given in the DIVA-HisDB paper. [s1]

## Compute
- Not stated, apart from the authors' remark that full-resolution pixel labelling "would become quite time-consuming", hence the 4x down-scaling. [s1]
