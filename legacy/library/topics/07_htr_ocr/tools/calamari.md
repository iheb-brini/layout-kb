---
type: tool
name: Calamari OCR
license: Apache-2.0
language: Python
capabilities: [ocr]
last_release: "2.x"
last_release_date: 2023-06
active: true
url: https://github.com/Calamari-OCR/calamari
docker: false
status: drafted
last_updated: 2026-05-12
---

# Calamari OCR

## TL;DR
Line-level OCR engine using CNN+LSTM with CTC loss, designed for historical documents; notable for its model-voting (ensemble) mechanism that improves accuracy on difficult material.

## What it is / what it does
Calamari OCR was created by Christoph Wick at FAU Erlangen and is designed specifically for recognizing pre-segmented text line images from historical documents. It is not a full pipeline — it requires text lines to be extracted upstream (e.g., by kraken, LAREX, or OCRopus).

Its distinctive feature is multi-model voting: several independently trained models are run on the same line and their outputs are combined via confidence-weighted voting, substantially improving accuracy on degraded or ambiguous text. Cross-fold training supports robust model ensembles. The engine is integrated into both the OCR-D framework and the OCR4all web application.

## When to use it
- When text line images are already extracted and recognition is the remaining step.
- Historical printed documents where an ensemble of models can compensate for degradation.
- Inside OCR-D or OCR4all pipelines where it is a standard component.
- When TensorFlow-based training infrastructure is already in place.

## When NOT to use it
- When end-to-end segmentation + recognition is needed — use kraken instead.
- Modern documents — Tesseract or docTR are simpler alternatives.
- Handwritten text with complex cursive scripts — kraken's HTR models may handle these better.

## How it connects
- Used by: ocr-d (as a processor module), ocr4all (recognition step)
- Improves on: earlier CTC-based OCR engines for historical documents
- Datasets: ground truth produced via LAREX, eScriptorium workflows
- Related: kraken, ocr-d, ocr4all, tesseract

## Notes
Calamari 2 (Calamari-OCR v2) was in development as of 2023. Created at University of Wurzburg alongside OCR4all and LAREX; the three tools form a coherent stack for historical printed book OCR.

## Sources
- Repo: https://github.com/Calamari-OCR/calamari
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-12
