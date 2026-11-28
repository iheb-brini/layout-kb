---
type: dataset
name: Riksarkivet HTR Dataset
year: 2024
pages: unknown
scripts: [latin]
languages: [Swedish, Latin]
annotation_type: [lines, regions, transcription]
format: page_xml
license: open
url: https://huggingface.co/Riksarkivet
url_status: verified
last_checked: 2026-07-05
topics: [htr_ocr, layout_analysis]
priority: high
status: drafted
last_updated: 2026-07-05
---

# Riksarkivet HTR Dataset

## TL;DR
The Swedish National Archive's 2024 HuggingFace release providing 565,000 text lines from Swedish church and administrative records (1600s–1900s) with region/line segmentation and transcriptions.

## What it is / what it does
Riksarkivet (the Swedish National Archive) released a large-scale HTR training dataset in 2024 via HuggingFace. It comprises approximately 565,000 text lines drawn from Swedish historical administrative records including church records (kyrkoböcker), census records (folkräkningar), and estate inventories (bouppteckningar), spanning the 1600s–1900s.

Annotations include region and line segmentation alongside transcriptions. The dataset is the product of long-term digitization collaboration between Riksarkivet, Transkribus, and research groups. Scripts include Swedish cursive (often Gothic-influenced Kurrent-style) and Latin in earlier records.

## When to use it
- Training HTR models for Swedish historical administrative documents.
- Line segmentation for Gothic/Kurrent-adjacent cursive scripts.
- Cross-lingual transfer experiments from Swedish to other Northern European archival scripts.
- LTU-adjacent research — direct institutional relevance given LTU's location in Sweden.

## When NOT to use it
- Arabic, medieval Latin, or non-Swedish historical scripts.
- When formal benchmark splits with published baselines are required — this is a training resource rather than a standard competition dataset.

## How it connects
- Used by: Riksarkivet HTR-pipeline, Transkribus models for Swedish
- Improves on: earlier smaller Swedish HTR datasets
- Datasets: complements kansallisarkisto (Finnish archive, similar domain)
- Related: kansallisarkisto, churro-ds

## Notes
Direct LTU relevance: Riksarkivet data and Swedish archival documents are natural collaboration partners for LTU postdoc research. The Riksarkivet GitHub (https://github.com/Riksarkivet) also hosts HTR pipeline tools. The 565K line count makes this one of the largest national archive HTR releases.

## Sources
- Primary URL: https://huggingface.co/Riksarkivet
- Riksarkivet GitHub: https://github.com/Riksarkivet
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md` §1.13; `docs/01_original_prompt/complex_historical_datasets.md` §National Archive Datasets
