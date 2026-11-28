---
type: paper
key: kiessling-2020-kraken
title: "A Modular Region and Text Line Layout Analysis System"
authors: [Kiessling]
year: 2020
venue: ICFHR
doi: ""
arxiv: ""
topics: [text_line, layout_analysis, htr_ocr]
introduces: []
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# Kiessling (2020) — kraken Layout Analysis

## TL;DR
Describes kraken's modular baseline detection and region segmentation system: a VGSL-specified neural network predicts a baseline heatmap and region type map, which are vectorized into PAGE XML polylines supporting curved baselines and right-to-left scripts.

## What it is / what it does
The paper describes the segmentation architecture within the kraken open-source OCR system. A VGSL-specified (Variable-size Graph Specification Language) neural network — typically a small U-Net or ResNet variant — predicts two outputs simultaneously: (a) a baseline heatmap (probability per pixel of belonging to a baseline) and (b) a region type map (text region, image region, etc.).

Baselines are extracted from the heatmap by vectorizing high-probability pixels into polylines using connected component tracing and line simplification, yielding flexible polylines with variable numbers of points that naturally represent curved baselines. Bounding polygons are computed from the baselines by projecting above and below based on estimated line height.

Kraken natively supports right-to-left and bidirectional scripts (Arabic, Hebrew, Syriac). Pre-trained models on Zenodo cover Latin medieval, Arabic, Hebrew, Greek, Syriac, and many other scripts. The companion tool eScriptorium provides a web interface for annotation and training. By version 7.0.0 (2025), kraken added hybrid neural reading order prediction, a plugin system, and WandB logging.

## When to use it
- End-to-end historical document processing pipeline (layout + HTR).
- Arabic, Hebrew, and other complex scripts with right-to-left or bidirectional text.
- When PAGE XML output is required for Transkribus/eScriptorium compatibility.
- Fine-tuning on a new manuscript collection with limited annotation.

## When NOT to use it
- Large-scale modern document layout analysis where PubLayNet-pretrained models suffice.
- When a commercial tool with managed infrastructure is preferred (kraken is self-hosted).

## How it connects
- Improves on: dhsegment (adds native RTL support, integrated HTR pipeline, polyline vectorization)
- Related: ares-oliveira-2018-dhsegment, gruning-2019-arunet (similar two-stage paradigm)
- Datasets: badam (Arabic baseline detection), cbad-2017, cbad-2019
- Used by: eScriptorium (companion annotation platform)

## Notes
Benjamin Kiessling (PSL University, Paris). Kraken is the most complete open-source tool for historical document processing as of 2025. The paper formalizes the baseline detection approach used in kraken; it should be cited alongside tool usage. License: Apache 2.0. URL: `https://github.com/mittagessen/kraken`.

## Sources
- Originally extracted from: `docs/01_original_prompt/literature_study.md` §3.2, §8.1, `docs/01_original_prompt/comprehensive_literature_review.md` §11.2
- Last checked: 2026-05-12
