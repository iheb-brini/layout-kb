---
type: dataset
name: CATMuS Medieval
year: 2024
pages: unknown
scripts: [latin]
languages: [Latin, French, English, German, Italian, Spanish, Portuguese, Occitan, Catalan, Dutch]
annotation_type: [lines, transcription]
format: page_xml
license: open
url: https://huggingface.co/datasets/CATMuS/medieval
url_status: verified
last_checked: 2026-07-05
topics: [htr_ocr, layout_analysis]
priority: high
status: drafted
last_updated: 2026-07-05
---

# CATMuS Medieval

## TL;DR
A 2024 multilingual medieval manuscript HTR dataset with 160,000+ lines and 5 million+ characters across 10 languages, freely available on HuggingFace with SegmOnto zone annotations.

## What it is / what it does
CATMuS Medieval (Consistent Approaches to Transcribing Manuscripts) is a community effort that aggregates ground-truth transcription data from multiple medieval European manuscript collections. The 2024 release provides over 160,000 lines and more than 5 million characters across 10 languages — Latin, French, English, German, Italian, Spanish, Portuguese, Occitan, Catalan, and Dutch.

Annotations follow the SegmOnto standard for layout zones (MainZone, MarginZone, NumberingZone, DropCapitalZone, etc.) in PAGE XML and ALTO formats. The dataset is hosted on HuggingFace and is freely accessible.

A separate segmentation-focused variant exists: CATMuS Medieval Segmentation, which covers 200+ manuscripts with SegmOnto zone polygons.

## When to use it
- Training multilingual medieval HTR models.
- Layout zone classification across multiple European medieval manuscript traditions.
- Fine-tuning transformer-based HTR models (e.g., TrOCR) on medieval scripts.
- Cross-lingual generalization experiments for medieval documents.

## When NOT to use it
- Arabic, Hebrew, or non-Latin script manuscripts.
- When a fixed evaluation split with established published baselines is needed (the aggregated nature makes strict comparison harder).
- Modern or printed document OCR.

## How it connects
- Used by: kraken, eScriptorium HTR training pipelines
- Improves on: individual manuscript-specific datasets (CREMMA, HTRomance); aggregates them
- Datasets: overlaps with cremma-medieval, complements horae-lsv2
- Related: cremma-medieval, horae-lsv2

## Notes
CATMuS is part of the SegmOnto ecosystem (alongside CREMMA Medieval, HTRomance, Gallic(orpor)a). The standardized zone vocabulary enables cross-dataset training, which is a key advantage over earlier siloed manuscript transcription datasets.

## Sources
- Primary URL: https://huggingface.co/datasets/CATMuS/medieval
- Segmentation variant: https://huggingface.co/datasets/CATMuS/medieval-segmentation
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/complex_historical_datasets.md` §Medieval European Manuscripts; `docs/01_original_prompt/layout_analysis_datasets.md` §Medieval European Manuscripts
