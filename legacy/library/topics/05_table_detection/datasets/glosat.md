---
type: dataset
name: GloSAT
year: 2021
pages: 500
scripts: [latin]
languages: [English]
annotation_type: [tables]
format: custom
license: open
url: https://zenodo.org/records/5363457
url_status: verified
last_checked: 2026-07-05
topics: [table]
priority: medium
status: drafted
last_updated: 2026-07-05
---

# GloSAT

## TL;DR
A niche 2021 dataset of 500 pages of historical meteorological observation logbooks with table, cell, and heading region annotations — the main public benchmark for tables in historical scientific documents.

## What it is / what it does
GloSAT (Global Surface Air Temperature) is a historical table dataset derived from meteorological logbooks archived as part of the Global Surface Air Temperature project. It contains 500 page images of handwritten and typed weather observation tables, annotated with table regions, individual cell boundaries, and column/row headings.

Unlike modern table datasets (PubTables-1M, TableBank) that target clean typeset scientific papers, GloSAT covers the messier reality of historical tabular records: variable-width columns, handwritten entries within printed table skeletons, faded ink, physical damage, and non-uniform cell heights.

## When to use it
- Evaluating table detection and cell segmentation on historical documents.
- Training models to locate tables in archival logbooks, census records, or similar structured records.
- The only publicly available annotated historical table dataset of significant scale before 2025.

## When NOT to use it
- Modern typeset table detection — use PubTables-1M or TableBank.
- Non-tabular layout analysis.
- General historical manuscript layout (tables only; no text line or region annotations).

## How it connects
- Used by: historical document table detection research
- Improves on: ICDAR 2019 cTDaR historical track (limited public release)
- Datasets: complements pubtables-1m (modern tables), tablebank (modern detection)
- Related: pubtables-1m, tablebank, finnish-church-records

## Notes
Historical table detection is an identified gap in the field. Church records (birth/death/marriage registers), census tables, and accounting ledgers are major target types with no standardized public benchmark until GloSAT and the 2025 UoS Data Rescue dataset. GloSAT is the most accessible starting point.

## Sources
- Primary URL: https://zenodo.org/records/5363457
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/complex_historical_datasets.md` §Historical Tables; `docs/01_original_prompt/datasets_and_tools.md` §3.4
