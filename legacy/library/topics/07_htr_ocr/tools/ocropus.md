---
type: tool
name: OCRopus / OCRopy
license: Apache-2.0
language: Python
capabilities: [preprocessing, layout, ocr]
last_release: "ocropy archived"
last_release_date: 2019-01
active: false
url: https://github.com/ocropus-archive/DUP-ocropy
docker: false
status: drafted
last_updated: 2026-05-12
---

# OCRopus / OCRopy

## TL;DR
Thomas Breuel's modular historical OCR system (DFKI/Google) that pioneered LSTM-based text recognition for historical documents; the classical Python 2 components are archived, but its architectural ideas (binarization, whitespace-based column detection, LSTM recognition) remain highly influential.

## What it is / what it does
OCRopus is an open-source document analysis and OCR system originally developed by Thomas Breuel at DFKI Kaiserslautern and later Google. The project has multiple naming iterations: OCRopus (C++ era), ocropus/ocropy (Python 2.7 era), and OCRopus 3/4 (modern PyTorch era).

The classical pipeline separates three stages as distinct command-line tools: binarization (`ocropus-nlbin`), page segmentation (`ocropus-gpageseg`), and recognition (`ocropus-rpred`). The page segmentation uses morphological operations plus a maximal whitespace rectangle algorithm for column detection, followed by horizontal smearing for line grouping. The recognition engine uses a bidirectional 1D LSTM with CTC loss.

Kraken was forked from OCRopus/ocropy, adding right-to-left support and improved segmentation.

## When to use it
- Studying classical layout analysis algorithms (whitespace rectangles, morphological smearing) as research references.
- Understanding the lineage of kraken (which is OCRopus-derived).
- Reproducing pre-2015 baseline results for historical document processing.

## When NOT to use it
- New projects — use kraken (the maintained successor) or any modern tool.
- Python 3 environments — ocropy requires Python 2.7; not compatible.
- Complex historical layouts — the whitespace-based column detection breaks on marginal notes, multi-column dense layouts, and curved baselines.

## How it connects
- Improved by: kraken (fork with RTL support and learned segmentation)
- Related: kraken, calamari, ocr-d, tesseract

## Notes
Historically significant as one of the first open-source LSTM-based OCR tools for historical documents. The `ocropus-gpageseg` whitespace rectangle algorithm is still described in document analysis courses as a canonical classical method. OCRopus 3/4 is a separate PyTorch rewrite by the same author.

## Sources
- Archived repo: https://github.com/ocropus-archive/DUP-ocropy
- Project page: https://ocropus.github.io/
- Originally extracted from: `docs/02_classical_methods/tools_and_repos.md`
- Last checked: 2026-05-12
