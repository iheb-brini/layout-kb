---
type: tool
name: docTR
license: Apache-2.0
language: Python
capabilities: [text_line, ocr]
last_release: "0.9.x"
last_release_date: 2025-01
active: true
url: https://github.com/mindee/doctr
docker: false
status: drafted
last_updated: 2026-05-12
---

# docTR

## TL;DR
Mindee's end-to-end OCR library combining text detection (DBNet/LinkNet/FAST) with text recognition (CRNN, SAR, ViTSTR, MASTER); designed for modern documents but architecturally transferable to historical material with fine-tuning.

## What it is / what it does
docTR (Document Text Recognition) is an open-source OCR library by Mindee supporting both PyTorch and TensorFlow backends. It provides a two-stage pipeline: text detection (finding word/line bounding boxes) followed by text recognition (reading the text within each box).

Detection models include DBNet, LinkNet, and FAST; recognition models include CRNN, SAR, ViTSTR, and MASTER. The library is notable for its clean API, good documentation, and active maintenance with regular releases. It supports multi-language recognition and exports results in various formats.

## When to use it
- Modern or semi-modern printed documents (invoices, forms, receipts) where high-accuracy end-to-end OCR is needed.
- Research comparing detection and recognition architectures on document images.
- When both PyTorch and TensorFlow deployment options must be supported.
- When a clean, well-documented Python OCR library is needed for integration into larger systems.

## When NOT to use it
- Historical handwritten documents — docTR models are not fine-tuned for historical material; kraken or Calamari are better suited.
- Layout analysis beyond text detection (regions, tables) — docTR does not produce layout region classifications.
- When PAGE XML or ALTO XML output is required — docTR outputs custom JSON/hOCR.

## How it connects
- Related: tesseract, calamari, kraken, ocr-d
- Datasets: trained on modern document datasets; not evaluated on historical benchmarks by default

## Notes
Not a historical document tool by design, but its detection architectures (DBNet, FAST) are applicable to historical text detection with fine-tuning. The dual PyTorch/TensorFlow backend is unusual and may simplify integration in environments where one backend is preferred.

## Sources
- Repo: https://github.com/mindee/doctr
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-12
