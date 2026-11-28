---
type: paper
key: nikolaidou-2022-survey
title: "A Survey of Historical Document Image Datasets"
authors: [Nikolaidou, Seuret, Mokayed, Liwicki]
year: 2022
venue: "International Journal on Document Analysis and Recognition"
doi: "10.1007/s10032-021-00386-6"
arxiv: ""
topics: [layout_analysis, text_line, htr_ocr]
introduces: []
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# Nikolaidou et al. (2022) — Survey of Historical Document Datasets

## TL;DR
Comprehensive IJDAR survey cataloging 56+ datasets for historical document image analysis covering layout analysis, text line detection, and HTR — authored by the DIVA/Fribourg group including Marcus Liwicki (now LTU).

## What it is / what it does
This survey provides a systematic catalog of available datasets for historical document image analysis, covering layout analysis, text line detection, and handwritten text recognition. The survey covers over 56 datasets across diverse scripts, time periods, and annotation types.

For each dataset, the survey documents: document type (manuscript, newspaper, printed book), script(s), language(s), size (number of pages/images), annotation type (baselines, regions, transcriptions, pixel-level), format, license, and availability. The survey identifies gaps in the dataset landscape, particularly for non-Latin scripts (Arabic, Hebrew, Ethiopic) and for tasks like reading order annotation.

Authors include Marcus Liwicki (now at LTU) and Mathias Seuret (frequent Liwicki collaborator), giving this survey direct relevance to the LTU project context.

## When to use it
- As the primary dataset survey citation for historical document analysis papers.
- When selecting datasets for training, evaluation, or cross-collection experiments.
- For identifying gaps in dataset coverage by script, language, or annotation type.

## When NOT to use it
- For datasets published after 2022 (Muharaf 2024, CATMuS 2024, etc. are not covered).
- For modern document datasets (PubLayNet, DocLayNet) — this survey focuses on historical.

## How it connects
- Covers datasets including: diva-hisdb (simistira-2016-divahisdb), cbad-2017, cbad-2019, badam
- Authors: Liwicki (LTU connection), Seuret (DIVA/Fribourg group)
- Related: comprehensive_literature_review.md §9 for complementary dataset table

## Notes
Venue: IJDAR vol. 25 (2022). The paper is cited in the comprehensive literature review as [CL15]. The LTU connection through Liwicki makes this survey a key reference for the postdoc project. The dataset landscape has grown since 2022 (Muharaf, CATMuS medieval segmentation, CoMMA), so this survey represents a 2022 snapshot.

## Sources
- DOI: 10.1007/s10032-021-00386-6
- Originally extracted from: `docs/01_original_prompt/comprehensive_literature_review.md` §7 [CL15], `docs/01_original_prompt/complex_historical_datasets.md`
- Last checked: 2026-05-12
