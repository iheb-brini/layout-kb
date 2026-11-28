---
type: tool
name: Tesseract OCR
license: Apache-2.0
language: C++
capabilities: [preprocessing, layout, ocr]
last_release: "5.3.x"
last_release_date: 2024-06
active: true
url: https://github.com/tesseract-ocr/tesseract
docker: false
status: drafted
last_updated: 2026-05-12
---

# Tesseract OCR

## TL;DR
The most widely deployed open-source OCR engine (HP Labs 1985, Google since 2006) with 100+ language models and a hybrid classical/LSTM pipeline; layout analysis is its weakest component and benefits from external segmentation for complex historical documents.

## What it is / what it does
Tesseract was developed at Hewlett-Packard Labs from 1985 to 1994, open-sourced in 2005, and maintained by Google since 2006. Tesseract 4/5 uses an LSTM-based recognizer by default while retaining the classical legacy engine (accessible via `--oem 0`).

The page segmentation pipeline uses 13 PSM (Page Segmentation Modes) ranging from fully automatic (PSM 3) to single character (PSM 10). The automatic mode applies tab-stop detection for column boundary finding (described by Ray Smith, ICDAR 2009), connected component analysis for character/word grouping, and a hybrid top-down/bottom-up approach. Tesseract requires Leptonica as a dependency for its underlying image processing.

## When to use it
- Wide-coverage OCR across 100+ languages on reasonably clean printed documents.
- Pipelines where Tesseract's output format (hOCR, ALTO) is integrated into existing infrastructure.
- When combined with an external layout analysis tool that feeds pre-segmented line images.
- OCR-D workflows where `ocrd_tesseract` is used as a recognition processor.

## When NOT to use it
- Historical handwritten documents — Tesseract's models are trained on printed text only.
- Complex historical printed layouts — the built-in page segmentation struggles with marginal annotations, irregular columns, and degraded documents.
- When high accuracy on degraded historical documents is required — Calamari or kraken are better suited.

## How it connects
- Used by: ocr-d (as `ocrd_tesseract` processor), layoutparser (OCR integration)
- Improves on: classical rule-based OCR engines
- Related: leptonica (required dependency), calamari, kraken, ocropus

## Notes
Leptonica is a required dependency — Tesseract delegates all low-level image processing to it. The legacy layout analysis engine (v3 architecture) is still accessed via `--oem 0` in Tesseract 5. Best practice for historical documents: use an external segmentation tool (kraken, dhSegment-torch) and feed pre-cropped lines to Tesseract for recognition only.

## Sources
- Repo: https://github.com/tesseract-ocr/tesseract
- Docs: https://tesseract-ocr.github.io/tessdoc/
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`, `docs/02_classical_methods/tools_and_repos.md`
- Last checked: 2026-05-12
