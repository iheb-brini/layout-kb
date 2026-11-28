---
type: tool
name: Olena / SCRIBO
license: GPL-3.0
language: C++
capabilities: [preprocessing, layout]
last_release: "2.1"
last_release_date: 2014-07
active: false
url: https://olena.lrde.epita.fr/
docker: false
status: drafted
last_updated: 2026-05-12
---

# Olena / SCRIBO

## TL;DR
EPITA LRDE's generic image processing platform (Olena) with a document analysis module (SCRIBO) providing binarization, text detection, and layout segmentation via mathematical morphology; unmaintained since 2014 but kept alive through OCR-D and Indic-OCR forks.

## What it is / what it does
Olena is a C++ image processing platform built on the Generic Programming paradigm, developed at LRDE (Laboratoire de Recherche et Developpement de l'EPITA) in Paris. Its SCRIBO module adds document image analysis functionality: preprocessing and binarization (Sauvola-based methods), text detection and line extraction, page segmentation into text/image/separator regions, and document reconstruction with export to XML, PDF, or HTML.

The framework uses morphological operations extensively and is designed so that algorithms are written generically, supporting multiple image types without code duplication.

The OCR-D project maintains an active fork (`ocrd_olena`) that wraps Olena's binarization algorithms as an OCR-D processor, keeping the binarization component in active use even though the main project is unmaintained.

## When to use it
- When Sauvola-based adaptive binarization for historical document preprocessing is needed as part of an OCR-D workflow (via `ocrd_olena`).
- Study of mathematical morphology-based document segmentation algorithms.
- Environments where the OCR-D `ocrd_olena` binarization processor is the required component.

## When NOT to use it
- New standalone projects — the original codebase is abandoned and C++ template-heavy, making it hard to build and extend.
- Deep learning-based segmentation — many modern tools far outperform rule-based morphological approaches.
- Handwritten document analysis — SCRIBO targets printed layouts.

## How it connects
- Used by: ocr-d (via `ocrd_olena` binarization wrapper)
- Related: leptonica (similar niche: image processing library for document preprocessing), scantailor, tesseract

## Notes
The main ongoing relevance is through `ocrd_olena` in OCR-D pipelines. SCRIBO's historical document layout demo is documented at `https://olena.lrde.epita.fr/demos/historical_document_layout_analysis.php`. The Indic-OCR fork extends it for South Asian scripts.

## Sources
- Official site: https://olena.lrde.epita.fr/
- OCR-D fork: https://github.com/OCR-D/olena
- ocrd_olena wrapper: https://github.com/OCR-D/ocrd_olena
- SCRIBO paper (ICDAR 2011): https://www.lrde.epita.fr/wiki/Publications/lazzara.11.icdar
- Originally extracted from: `docs/02_classical_methods/tools_and_repos.md`
- Last checked: 2026-05-12
