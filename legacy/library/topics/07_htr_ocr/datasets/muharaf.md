---
type: dataset
name: Muharaf
year: 2024
pages: 1644
scripts: [arabic]
languages: [Arabic]
annotation_type: [lines, regions, transcription]
format: page_xml
license: CC-BY-NC-SA-4.0
url: https://github.com/mehreenmehreen/muharaf
url_status: verified
last_checked: 2026-07-05
topics: [htr_ocr, layout_analysis]
priority: high
status: drafted
last_updated: 2026-07-05
---

# Muharaf

## TL;DR
The largest publicly available Arabic historical manuscript dataset with polygonal line annotations, layout labels, and transcriptions — 1,644 pages, 36,000+ lines, released in 2024.

## What it is / what it does
Muharaf is a 2024 Arabic handwritten manuscript dataset hosted on Zenodo under CC BY-NC-SA 4.0. It provides 1,644 pages with over 36,000 annotated text lines as polygons (not just baselines), along with page-level layout labels and text transcriptions. Annotations are in PAGE XML and JSON formats.

Unlike BADAM (baselines only) or RASM2018 (120 pages), Muharaf provides both the segmentation geometry and the ground-truth text, making it simultaneously useful for layout analysis, text line detection, and HTR training. It also annotates non-textual page elements: graphics, signatures, and crossed-out regions.

## When to use it
- Training HTR models for Arabic historical manuscripts.
- Layout analysis on Arabic manuscripts that goes beyond baseline detection.
- Multi-task experiments combining segmentation and recognition.
- The richest single Arabic dataset for line-level annotation quality and scale.

## When NOT to use it
- Commercial applications — the CC BY-NC-SA license prohibits commercial use.
- Latin-script manuscripts or printed documents.
- When baselines-only format is required (the polygon annotations require different processing).

## How it connects
- Used by: kraken-compatible training pipelines (PAGE XML input)
- Improves on: badam (adds polygons and transcription), rasam (larger scale)
- Datasets: complements rasam, rasm-2018, vml-hd
- Related: badam, rasam

## Notes
Muharaf partially closes the Arabic layout analysis dataset gap identified in the literature. The combination of polygonal line annotations and transcriptions makes it one of the few datasets where a full HTR pipeline (segment + recognize) can be trained and evaluated end-to-end on Arabic manuscripts.

## Sources
- Primary URL: https://github.com/mehreenmehreen/muharaf
- Also on Zenodo (CC BY-NC-SA)
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/complex_historical_datasets.md` §Arabic/Islamic Manuscripts; `docs/01_original_prompt/layout_analysis_datasets.md` §Arabic/Islamic Manuscripts
