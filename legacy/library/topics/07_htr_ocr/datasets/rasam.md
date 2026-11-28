---
type: dataset
name: RASAM
year: 2021
pages: 450
scripts: [arabic]
languages: [Arabic]
annotation_type: [lines, regions, transcription]
format: alto
license: open
url: https://github.com/calfa-co/rasam-dataset
url_status: verified
last_checked: 2026-07-05
topics: [htr_ocr, layout_analysis]
priority: medium
status: drafted
last_updated: 2026-07-05
---

# RASAM

## TL;DR
A 2021 French-Arabic manuscript dataset with 450 images and 11,000+ line annotations including text transcriptions, released by Calfa in ALTO XML format.

## What it is / what it does
RASAM (Reading Arabic Script in Archival Manuscripts) was released in 2021 by Calfa, a company specializing in historical document digitization. It contains 450 page images with approximately 11,000 text lines annotated for line segmentation and transcription. Annotations are stored in ALTO XML format.

The dataset was created to support HTR development for Arabic historical manuscripts and provides both the segmentation geometry and corresponding transcriptions, making it suitable for training end-to-end recognition pipelines.

## When to use it
- Training or evaluating Arabic HTR models on historical manuscripts.
- Line segmentation benchmarking on Arabic-script documents.
- Combined with RASM2018 or Muharaf for larger Arabic manuscript training sets.

## When NOT to use it
- Latin-script or non-Arabic manuscripts.
- When PAGE XML is specifically required as input format (ALTO XML is used here).
- Large-scale training — 450 pages is modest; combine with Muharaf for better coverage.

## How it connects
- Used by: Calfa HTR tools, kraken-compatible ALTO workflows
- Improves on: earlier Arabic manuscript datasets with fewer transcriptions
- Datasets: complements muharaf, rasm-2018, badam
- Related: rasm-2018, muharaf

## Notes
RASAM and RASM2018 are distinct datasets despite similar names: RASAM is from Calfa (2021, ALTO, 450 pages) while RASM2018 is from PRImA (2018, PAGE XML, 120 pages, more region-level). Both are useful for Arabic manuscript HTR but cover different aspects.

## Sources
- Primary URL: https://github.com/calfa-co/rasam-dataset
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/complex_historical_datasets.md` §Arabic/Islamic Manuscripts; `docs/01_original_prompt/layout_analysis_datasets.md` §Arabic/Islamic Manuscripts
