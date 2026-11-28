---
type: dataset
name: VML-AHTE
year: 2020
pages: 30
scripts: [arabic]
languages: [Arabic]
annotation_type: [lines, transcription]
format: page_xml
license: open
url: https://github.com/beratkurar/arabic_handwritten_textline_extraction_dataset
url_status: verified
last_checked: 2026-07-05
topics: [text_line, htr_ocr]
priority: high
status: drafted
last_updated: 2026-07-05
---

# VML-AHTE

## TL;DR
An Arabic Handwritten Text (line segmentation + recognition) benchmark from the VML lab, notable for dense, multi-layered diacritics that make text-line boundary definition unusually hard.

## What it is / what it does
VML-AHTE (Arabic Handwritten Text) provides historical Arabic manuscript pages with challenging vertical spacing: complex diacritics sit far above and below the main character bodies, causing touching components across adjacent lines. It is widely used to test instance segmentation (Mask R-CNN) and multi-task models on the specific problem of assigning diacritics to the correct line.

## When to use it
- Testing line segmentation where **diacritic-induced touching components** are the main challenge.
- Instance-aware methods that must separate closely spaced Arabic lines.
- Joint line-segmentation + recognition experiments on Arabic.

## When NOT to use it
- Multi-orientation/curved robustness — use vml-moc for that.
- Latin-script tasks.

## How it connects
- Used by: instance segmentation methods (mask-rcnn-docs), gan-tls
- Datasets: complements vml-moc (orientation), muharaf and rasam (Arabic region/line GT)
- Related: hi-sam-method, seamformer

## Notes
Together with vml-moc, this pair covers the two hardest Arabic sub-problems (diacritics and orientation) relevant to the project. Year and page count to confirm in M2.

## Sources
- Primary URL: https://github.com/beratkurar/arabic_handwritten_textline_extraction_dataset
- Note: 20 training + 10 test pages, pixel labels + PAGE XML, labeled by native Arabic speakers (repo README, checked 2026-07-05); original BGU zip link likely dead
- Reported in: `docs/deep-research-gemini/Historical Text Line Detection Research.md` (dataset table); GAN-based TLS, IJDAR 2025
- Last checked: 2026-07-05
- Originally extracted from: `docs/deep-research-gemini/document_analysis_papers_extraction.md` §9
