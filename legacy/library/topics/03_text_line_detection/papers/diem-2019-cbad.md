---
type: paper
key: diem-2019-cbad
title: "cBAD: ICDAR2019 Competition on Baseline Detection"
authors: [Diem, Kleber, Fiel, Gruning, Gatos]
year: 2019
venue: ICDAR
doi: "10.1109/ICDAR.2019.00249"
arxiv: ""
topics: [text_line]
introduces: []
uses_datasets: [cbad-2019]
status: drafted
last_updated: 2026-05-12
---

# Diem et al. (2019) — cBAD 2019

## TL;DR
Extends the 2017 cBAD competition with a larger, more diverse dataset including Arabic and Hebrew manuscripts, confirming that two-stage semantic-segmentation plus clustering methods are the dominant paradigm with top F-values of 0.85–0.92.

## What it is / what it does
cBAD 2019 extends the 2017 competition with more diverse manuscripts and adds Arabic and Hebrew scripts to the test set. The same P-val/R-val/F-val tolerance-based evaluation framework is used. Simple and Complex tracks are retained; the Complex track specifically challenges methods with curved, overlapping, densely packed, and multi-script baselines.

Top F-values range from 0.85–0.92 depending on track and document difficulty. Deep learning methods (two-stage: semantic segmentation + vectorization/clustering) continue to dominate. Methods evaluated include refined versions of ARU-Net, dhSegment, and kraken. The competition confirmed that the two-stage paradigm established in 2017 remains the dominant approach.

## When to use it
- As the 2019-era benchmark citation for historical baseline detection.
- When evaluating methods on Arabic or Hebrew manuscript baselines (added in 2019).
- For comparison with post-2017 methods that target the extended dataset.

## When NOT to use it
- When the 2017 Simple Track subset is needed for reproducibility (use diem-2017-cbad).
- For region-level (polygon) evaluation — cBAD focuses on baselines only.

## How it connects
- Extends: diem-2017-cbad
- Dataset: cbad-2019
- Evaluated methods include: gruning-2019-arunet, ares-oliveira-2018-dhsegment, kiessling-2020-kraken
- Related: kiessling-2019-badam (Arabic baseline dataset, companion work)

## Notes
The 2019 extension is particularly important for the LTU Arabic manuscript focus because it added non-Latin scripts. The competition found that methods trained on Latin manuscripts generalized poorly to Arabic/Hebrew, motivating script-specific work like BADAM.

## Sources
- DOI: 10.1109/ICDAR.2019.00249
- Originally extracted from: `docs/01_original_prompt/literature_study.md` §3.2, §7.2, `docs/01_original_prompt/comprehensive_literature_review.md` §7 [CL17]
- Last checked: 2026-05-12
