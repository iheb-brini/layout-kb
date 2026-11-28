---
type: paper
key: simistira-2016-divahisdb
title: "DIVA-HisDB: A Precisely Annotated Large Dataset of Challenging Medieval Manuscripts"
authors: [Simistira, Seuret, Eichenberger, Garz, Liwicki, Ingold]
year: 2016
venue: ICFHR
doi: "10.1109/ICFHR.2016.0046"
arxiv: ""
topics: [layout_analysis, text_line]
introduces: []
uses_datasets: [diva-hisdb]
status: drafted
last_updated: 2026-05-12
---

# Simistira et al. (2016) — DIVA-HisDB

## TL;DR
Introduces DIVA-HisDB: 150 pages from three medieval manuscripts with pixel-level ground truth annotations in four categories (main text body, decorations, comments/glosses, background) — the primary benchmark for historical document layout analysis.

## What it is / what it does
DIVA-HisDB comprises 150 pages drawn from three medieval manuscript books: CSG18 (St. Gall Psalter), CSG863, and CB55. Pixel-level ground truth was created by experts in medieval studies, annotating four categories: main text body, decorations, comments/glosses (marginalia/interlinear), and background.

The dataset was designed to benchmark layout analysis methods specifically on the challenges of historical manuscripts: irregular spacing, degraded ink, decorative initials, inter-linear glosses, and varied layout structure across different manuscript traditions. Train/validation/test splits are standardized.

Top methods achieve pixel IoU approximately 85–92% for main text, with lower scores for comments and decorations, reflecting the greater variability of these categories. The dataset is hosted at the University of Fribourg DIVA group. Note: Marcus Liwicki (now at LTU) is a co-author.

## When to use it
- As the primary evaluation benchmark for historical document layout analysis methods.
- When comparing against dhSegment, ARU-Net, or U-Net baselines on historical data.
- For training and evaluation of pixel-level segmentation models on medieval manuscripts.

## When NOT to use it
- When baseline (polyline) detection rather than pixel-level region segmentation is needed — use cBAD.
- When Arabic or non-Latin scripts are the target — DIVA-HisDB is exclusively Latin medieval.
- When scale matters — 150 pages is small; models need careful regularization.

## How it connects
- Dataset used by: ares-oliveira-2018-dhsegment (evaluated on DIVA-HisDB), gruning-2019-arunet
- Related: diem-2017-cbad (complementary benchmark for baseline detection)
- Authors: includes Liwicki (LTU connection), Ingold (DIVA/Fribourg group)

## Notes
The DIVA-HisDB paper is both a dataset paper and a methods paper — it includes baseline results using several classical and early CNN methods. The "DIVA" name refers to the Document Image and Visual Analytics group at the University of Fribourg. Dataset URL: `https://diuf.unifr.ch/main/hisdoc/diva-hisdoc`.

## Sources
- DOI: 10.1109/ICFHR.2016.0046
- Originally extracted from: `docs/01_original_prompt/literature_study.md` §6.2, `docs/01_original_prompt/comprehensive_literature_review.md` §3.4 [D19]
- Last checked: 2026-05-12
