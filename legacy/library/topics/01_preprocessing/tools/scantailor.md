---
type: tool
name: ScanTailor
license: GPL-3.0
language: C++
capabilities: [preprocessing]
last_release: "ScanTailor Advanced"
last_release_date: 2022-01
active: false
url: https://github.com/4lex4/scantailor-advanced
docker: false
status: drafted
last_updated: 2026-05-12
---

# ScanTailor

## TL;DR
Interactive post-processing tool for book scans that handles page splitting, deskewing, content detection, and binarization; not a layout analysis research tool, but essential in scan-to-OCR digitization workflows for historical documents.

## What it is / what it does
ScanTailor, originally by Joseph Artsimovich (2007-2014), is a GUI and CLI tool designed for the book scanning community. It takes raw scan images and prepares them for OCR through a standardized workflow: fix orientation, split dual-page spreads, deskew, detect content area, set margins, and binarize.

The content area detection distinguishes the text/image content from margins and background. Binarization supports Otsu global thresholding, Sauvola local adaptive thresholding, and Wolf thresholding, with illumination normalization pre-processing.

The original project is unmaintained since ~2014. The community fork ScanTailor Advanced (by 4lex4) merges features from ScanTailor Featured and ScanTailor Enhanced and continues to receive updates.

## When to use it
- Batch preprocessing of physically scanned historical book pages before feeding to OCR.
- When dual-page spreads need automatic splitting before further processing.
- Digitization workflows at archives or libraries where scan quality needs standardization.

## When NOT to use it
- Fine-grained layout analysis or region classification — ScanTailor only handles page geometry and binarization, not semantic layout.
- Text line or region segmentation — use kraken, dhSegment-torch, or LAREX for that.
- Fully automated pipelines without human review — ScanTailor is most valuable with manual correction of content area detection.

## How it connects
- Related: leptonica (similar preprocessing niche), olena-scribo
- Datasets: output from ScanTailor is commonly input to OCR pipelines using kraken, Tesseract, or OCR-D

## Notes
ScanTailor Advanced is the recommended variant as of 2022. The original `scantailor/scantailor` repository is effectively frozen. Commonly used by Riksarkivet-style scan digitization workflows before OCR processing.

## Sources
- ScanTailor Advanced: https://github.com/4lex4/scantailor-advanced
- Original repo: https://github.com/scantailor/scantailor
- Official site: https://scantailor.org/
- Originally extracted from: `docs/02_classical_methods/tools_and_repos.md`
- Last checked: 2026-05-12
