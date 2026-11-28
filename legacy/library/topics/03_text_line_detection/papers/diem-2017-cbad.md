---
type: paper
key: diem-2017-cbad
title: "cBAD: ICDAR2017 Competition on Baseline Detection"
authors: [Diem, Kleber, Fiel, Gruning, Gatos]
year: 2017
venue: ICDAR
doi: "10.1109/ICDAR.2017.249"
arxiv: ""
topics: [text_line]
introduces: []
uses_datasets: [cbad-2017]
status: drafted
last_updated: 2026-05-12
---

# Diem et al. (2017) — cBAD 2017

## TL;DR
Establishes the cBAD 2017 baseline detection competition and dataset: the first large-scale standardized benchmark for historical document baseline detection, with evaluation metrics (P-val, R-val, F-val) based on tolerance-based polyline matching.

## What it is / what it does
The cBAD (Competition on Baseline Detection) 2017 paper defines the baseline detection task and evaluation framework. Baselines are polylines following the bottom of text bodies for each text line. Two tracks are defined: Simple (relatively clean manuscripts with mostly straight baselines) and Complex (curved, overlapping, densely packed, multi-script baselines).

The evaluation uses tolerance-based matching: a predicted baseline is matched to a ground truth baseline if it falls within a pixel tolerance (scaled by estimated line height). Metrics are Precision (P-val), Recall (R-val), and F-value (F-val) at the matched baseline level.

Top results show deep learning methods significantly outperforming classical approaches. The Simple/Complex track top F-values: approximately 0.882/0.808 (BYU DMRZ team), with ARU-Net and dhSegment-based entries also competitive.

## When to use it
- As the standard evaluation framework for historical document baseline detection papers.
- When citing the definition of P-val/R-val/F-val metrics for baseline detection.
- For comparison against the 2017 competition results.

## When NOT to use it
- For evaluation on Arabic/Hebrew scripts — these were added in cBAD 2019.
- When region-level (polygon) rather than baseline-level evaluation is needed.

## How it connects
- Dataset: cbad-2017
- Evaluated methods include: gruning-2019-arunet, ares-oliveira-2018-dhsegment
- Follows up: diem-2019-cbad (extended competition)
- Evaluation tool: `https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme`

## Notes
Diem and Kleber are from TU Wien; Gruning from University of Rostock; Gatos from NCSR Demokritos. The combination of competition organizers (Diem, Kleber) and top method developers (Gruning) as co-authors gives this paper unique authority. The cBAD competition series established the field's standard evaluation methodology for baseline detection.

## Sources
- DOI: 10.1109/ICDAR.2017.249
- Originally extracted from: `docs/01_original_prompt/literature_study.md` §3.2, §7.1, `docs/01_original_prompt/comprehensive_literature_review.md` §7 [CL16]
- Last checked: 2026-05-12
