---
type: tool
name: Surya
license: GPL-3.0
language: Python
capabilities: [text_line, ocr, layout]
last_release: "0.x"
last_release_date: 2025-01
active: true
url: https://github.com/VikParuchuri/surya
docker: false
status: drafted
last_updated: 2026-05-12
---

# Surya

## TL;DR
Newer transformer-based text detection and OCR tool supporting 90+ languages with fast inference; gaining attention in 2024-2025 but primarily demonstrated on modern documents.

## What it is / what it does
Surya is an open-source OCR system by Vik Paruchuri that uses transformer-based architectures for both line detection and text recognition. It supports over 90 languages and is designed for fast inference on modern documents. The tool covers text detection (finding line bounding boxes), OCR (reading text), layout analysis, and reading order detection as separate modules.

Development has been active through 2024-2025 with regular releases. The primary focus has been modern printed documents (PDFs, scanned books, invoices) rather than historical handwritten material.

## When to use it
- Modern printed documents across a wide range of languages (90+ supported).
- When a lightweight, easy-to-install OCR tool with active maintenance is needed.
- As an alternative to Tesseract for multi-language printed document OCR.

## When NOT to use it
- Historical handwritten documents — no specific training or evaluation on historical material.
- When an open license (non-copyleft) is required — GPL-3.0 restricts proprietary use.
- Research requiring reproducibility with established baselines — Surya is newer and less cited than Tesseract or Calamari.

## How it connects
- Related: tesseract, doctr, calamari, kraken

## Notes
Surya's architecture (transformer-based line detection + OCR) is architecturally modern compared to LSTM-based Calamari, but its historical document applicability has not been published. GPL-3.0 is the same license as dhSegment-torch and P2PaLA. Monitoring for historical document application papers is warranted.

## Sources
- Repo: https://github.com/VikParuchuri/surya
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-12
