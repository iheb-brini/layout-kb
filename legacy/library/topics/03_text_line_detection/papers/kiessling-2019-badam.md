---
type: paper
key: kiessling-2019-badam
title: "BADAM: A Public Dataset for Baseline Detection in Arabic-script Manuscripts"
authors: [Kiessling, Ezra, Miller]
year: 2019
venue: "HIP (Workshop on Historical Document Imaging and Processing)"
doi: ""
arxiv: ""
topics: [text_line, htr_ocr]
introduces: []
uses_datasets: [badam]
status: drafted
last_updated: 2026-05-12
---

# Kiessling, Ezra & Miller (2019) — BADAM

## TL;DR
Introduces BADAM (~400 pages of Arabic-script manuscripts with baseline annotations in PAGE XML), the first public dataset specifically targeting baseline detection for Arabic-script historical manuscripts including right-to-left text, diacritics, and interlinear commentary.

## What it is / what it does
BADAM (Baseline Detection in Arabic-script Manuscripts) addresses the gap in baseline detection resources for non-Latin scripts. Arabic script presents particular challenges: right-to-left directionality, dense cursive connections, diacritics above and below the baseline, and interlinear commentary (hashiya — a common feature of Islamic manuscripts where commentaries appear between main text lines).

The dataset contains approximately 400 pages of Arabic-script manuscripts annotated with baselines in PAGE XML format. It was used to evaluate kraken and other tools on non-Latin scripts. The paper was presented at the HIP workshop co-located with ICDAR 2019.

The dataset is available at `https://github.com/mittagessen/badam` (verify URL). Authors: Benjamin Kiessling (kraken developer), and collaborators from Judaica and Islamic manuscript studies.

## When to use it
- Training or evaluating baseline detection models for Arabic-script manuscripts.
- Benchmarking methods that need to demonstrate script-independent performance.
- As the standard Arabic historical manuscript baseline dataset.

## When NOT to use it
- When Latin manuscript baselines are the target — use cbad-2017 or cbad-2019.
- When page-level region annotations rather than baselines are needed — use a layout dataset.

## How it connects
- Dataset: badam
- Used by: kiessling-2020-kraken (kraken evaluated on BADAM)
- Related: diem-2017-cbad, diem-2019-cbad (cBAD 2019 added Arabic to its test set, informed by BADAM)

## Notes
HIP (Historical Document Imaging and Processing) is a workshop co-located with ICDAR in odd years. The BADAM paper is part of the broader effort by Kiessling and collaborators to support Arabic, Hebrew, Syriac, and other non-Latin scripts in the kraken ecosystem. Interlinear commentary (hashiya) in Islamic manuscripts is a key challenge that BADAM helps address — directly relevant to the LTU Arabic manuscript focus.

## Sources
- Originally extracted from: `docs/01_original_prompt/literature_study.md` §3.2, §6.1, `docs/01_original_prompt/comprehensive_literature_review.md` §7 [CL1], §9.1
- Last checked: 2026-05-12
