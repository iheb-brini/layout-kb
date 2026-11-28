---
type: dataset
name: Kansallisarkisto HTR Dataset
year: 2024
pages: unknown
scripts: [latin]
languages: [Finnish, Swedish]
annotation_type: [lines, transcription]
format: page_xml
license: open
url: https://huggingface.co/Kansallisarkisto
url_status: verified
last_checked: 2026-07-05
topics: [htr_ocr]
priority: medium
status: drafted
last_updated: 2026-07-05
---

# Kansallisarkisto HTR Dataset

## TL;DR
The Finnish National Archive's 2024 HuggingFace release with 913,000 transcribed samples from Finnish and Swedish historical records — one of the largest national archive HTR datasets.

## What it is / what it does
Kansallisarkisto (the National Archives of Finland) released an HTR training corpus in 2024 via HuggingFace. It provides approximately 913,000 samples (text line images with transcriptions) from Finnish and Swedish historical records. The corpus covers administrative, church, and civil records spanning multiple centuries.

Finnish and Swedish were co-official languages for much of Finnish administrative history, so both scripts appear in the dataset. The scale (913K samples) is larger than the Riksarkivet release, making it one of the largest national archive HTR resources publicly available.

## When to use it
- Training HTR models for Finnish or Swedish historical documents.
- Large-scale pre-training for Nordic archival script recognition.
- Cross-archive evaluation together with the Riksarkivet dataset.

## When NOT to use it
- Non-Nordic archival documents.
- When segmentation annotations are needed — this is primarily a line transcription dataset.
- Modern Finnish or Swedish document OCR.

## How it connects
- Used by: Finnish/Swedish HTR model training
- Improves on: earlier smaller Finnish HTR datasets
- Datasets: complements riksarkivet (Swedish archive, similar domain)
- Related: riksarkivet, finnish-church-records

## Notes
Together with the Riksarkivet dataset, Kansallisarkisto forms a significant Nordic archival HTR resource. The Finnish Church Records dataset (Finnish-church-records) covers a specific sub-domain (migration records) with table-level annotations, while Kansallisarkisto provides broader coverage.

## Sources
- Primary URL: https://huggingface.co/Kansallisarkisto
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/complex_historical_datasets.md` §National Archive Datasets
