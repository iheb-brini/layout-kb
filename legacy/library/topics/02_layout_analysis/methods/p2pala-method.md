---
type: method
name: P2PaLA (Page to PAGE Layout Analysis)
family: cnn
task: [layout, text_line]
year_introduced: 2018
authors: [Quiros]
key_paper: ""
code: [p2pala]
status: drafted
last_updated: 2026-05-12
---

# P2PaLA (Page to PAGE Layout Analysis)

## TL;DR
A multi-task CNN that jointly predicts text baselines and region polygons, outputting PAGE XML directly; designed by Quiros (2018) as a production-ready pipeline integrated into the Transkribus ecosystem.

## What it is / what it does
P2PaLA (Page to PAGE Layout Analysis) is a multi-task learning approach to handwritten document layout analysis. The architecture uses a CNN to simultaneously predict baselines (represented as polylines) and region type boundaries (text, comment, decoration, etc.) within a single forward pass. By training jointly on both tasks, the model learns shared feature representations that improve performance on both.

The key practical feature is direct PAGE XML output: the system produces structured annotations compatible with Transkribus, eScriptorium, and other HTR tools, making it a complete pipeline component rather than a research prototype. It was designed as the production segmentation engine for the Transkribus platform and is one of the most widely deployed layout analysis methods in European cultural heritage digitisation.

## When to use it
- When PAGE XML output is required for direct integration with HTR pipelines.
- Multi-task scenarios where both baselines and region boundaries are needed simultaneously.
- Historical document collections in Transkribus workflows.
- When baseline detection and region segmentation can benefit from joint training.

## When NOT to use it
- Standalone baseline detection (ARU-Net or dhSegment may be more focused).
- Non-Transkribus environments where PAGE XML integration is not a priority.
- Scenarios requiring the latest SOTA (ARU-Net and newer methods may outperform it on raw metrics).
- As a standalone maintained tool (the standalone P2PaLA repository is less actively maintained; core ideas live in Transkribus).

## How it connects
- Related: arunet (ARU-Net uses a two-stage approach instead of multi-task), dhsegment (both U-Net-style pixel predictors for historical docs)
- Used by: transkribus (P2PaLA ideas integrated into platform)
- Datasets: cBAD 2017, HisDoc, custom Transkribus training data

## Notes
P2PaLA is historically significant as the bridge between academic baseline detection research and operational HTR systems. The multi-task objective aligns well with the need to jointly analyse baselines and regions in Arabic manuscripts with complex layouts.

## Sources
- Quiros, L. (2018). "Multi-Task Learning for Layout Analysis of Handwritten Documents." arXiv:1806.07842.
- Code: https://github.com/lquirosd/P2PaLA (GPL-3.0)
- Last checked: 2026-05-12
- Originally extracted from: `docs/01_original_prompt/literature_study.md`
