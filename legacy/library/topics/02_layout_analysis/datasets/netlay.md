---
type: dataset
name: NetLay
year: 2024
pages: 1300
scripts: [hebrew]
languages: [Hebrew]
annotation_type: [regions]
format: custom
license: open
url: https://edizionicafoscari.unive.it/en/edizioni4/riviste/magazen/2024/2/netlay-layout-classification-dataset-for-enhancing/
url_status: verified
last_checked: 2026-07-05
topics: [layout_analysis]
priority: low
status: stub
last_updated: 2026-07-05
---

# NetLay

## TL;DR
A dataset of 1,300+ printed Hebrew book pages labeled into four layout classes based on column and text-region count, for page-level layout classification.

## What it is / what it does
NetLay provides page-level ground truth for layout classification of printed Hebrew books, grouping pages into four classes by their column/text-region structure. It targets multi-label spatial feature extraction and layout-classification benchmarking rather than pixel- or line-level segmentation.

## How it connects
- Datasets: rare Hebrew-script layout resource; complements diva-hisdb (Latin), u-diads-bib (Latin/Syriac)
- Related: xy-cut, whitespace-rectangles (column structure)

## Sources
- Primary URL: https://edizionicafoscari.unive.it/en/edizioni4/riviste/magazen/2024/2/netlay-layout-classification-dataset-for-enhancing/
- Originally extracted from: `docs/deep-research-gemini/Historical Text Line Detection Research.md` §Benchmark Datasets
