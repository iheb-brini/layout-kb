---
type: dataset
name: CREMMA Medieval
year: 2022
pages: unknown
scripts: [latin]
languages: [French, Latin, Occitan]
annotation_type: [lines, transcription]
format: alto
license: CC-BY-4.0
url: https://github.com/HTR-United/cremma-medieval
url_status: verified
last_checked: 2026-07-05
topics: [htr_ocr]
priority: medium
status: drafted
last_updated: 2026-07-05
---

# CREMMA Medieval

## TL;DR
A 2022 open French medieval manuscript HTR dataset covering 15 manuscripts and 693,000+ characters, using SegmOnto zone vocabulary in ALTO XML format under CC-BY.

## What it is / what it does
CREMMA Medieval (Corpus pour la REconnaissance de Main-d'oeuvre Médiévale) is part of the HTR-United ecosystem and was released in 2022 under CC-BY. It covers 15 medieval manuscripts containing approximately 693,000 characters in French, Latin, and Occitan. Annotations follow the SegmOnto zone vocabulary in ALTO XML format.

The dataset is part of a broader CREMMA family that also includes CREMMA Medii Aevi (focused on Latin manuscripts, 8th–15th century) and contributes to the CATMuS Medieval aggregation effort.

## When to use it
- Training HTR models for medieval French/Occitan manuscripts.
- Experiments with SegmOnto zone-based layout in the ALTO format ecosystem.
- Combined training with CATMuS Medieval or other HTR-United datasets.

## When NOT to use it
- When scale is needed — individual manuscript-level datasets are limited; use CATMuS aggregation.
- Arabic or non-Latin manuscripts.
- Pixel-level or polygon-precise layout segmentation (ALTO line annotations, not pixel masks).

## How it connects
- Used by: HTR-United aggregation pipelines, kraken/eScriptorium training
- Improves on: individual manuscript one-off datasets
- Datasets: part of catmus-medieval aggregation; complements horae-lsv2
- Related: catmus-medieval, horae-lsv2

## Notes
CREMMA Medieval is significant primarily as part of the SegmOnto/HTR-United ecosystem — its value multiplies when combined with other HTR-United datasets. The CC-BY license is one of the most permissive available for historical document datasets.

## Sources
- Primary URL: https://github.com/HTR-United/cremma-medieval
- HTR-United hub: https://htr-united.github.io
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/complex_historical_datasets.md` §Medieval European Manuscripts; `docs/01_original_prompt/layout_analysis_datasets.md` §Medieval European Manuscripts
