---
type: dataset
name: TextBite
year: 2025
pages: 8449
scripts: [latin]
languages: [Czech]
annotation_type: [regions, reading_order]
format: custom
license: open
url: https://zenodo.org/records/15113923
url_status: verified
last_checked: 2026-07-05
topics: [layout_analysis, reading_order]
priority: medium
status: drafted
last_updated: 2026-07-05
---

# TextBite

## TL;DR
A 2025 Czech historical newspaper dataset of 8,449 pages (18th–20th century) with reading-order bounding boxes for segments and directed segment relationships — one of the largest historical reading-order datasets.

## What it is / what it does
TextBite was released in 2025 and covers 8,449 pages of Czech historical newspapers spanning the 18th through 20th centuries. The primary annotation contribution is reading-order information: segments (article portions, headings, captions) are annotated with bounding boxes and directed relationships indicating reading order between them.

This makes TextBite one of a small number of historical document datasets that explicitly addresses reading order — a recognized gap in historical document analysis. The data is freely available on Zenodo.

## When to use it
- Training or evaluating reading-order prediction models on historical newspapers.
- Layout analysis on Czech/Central European historical newspapers.
- Reading order as a structured prediction task (directed segment graph).

## When NOT to use it
- Non-newspaper historical document layouts.
- Manuscript (handwritten) documents — TextBite is newspaper-focused.
- Arabic or non-Latin-script documents.

## How it connects
- Used by: reading-order prediction models
- Improves on: most historical datasets that lack reading-order annotations
- Datasets: complements churro-ds (larger but different annotation type), chronicling-germany (newspapers but no reading order)
- Related: churro-ds, hjdataset, publaynet

## Notes
Reading-order annotations are rare in historical document datasets. TextBite and CHURRO-DS are the two 2025 releases specifically targeting this gap. TextBite focuses on Central European newspapers while CHURRO-DS covers 46 languages more broadly.

## Sources
- Primary URL: https://zenodo.org/records/15113923
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/complex_historical_datasets.md` §Historical Newspapers; `docs/01_original_prompt/missing_script_datasets.md` §Reading Order Datasets
