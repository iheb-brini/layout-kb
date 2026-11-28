---
type: tool
name: OCR-D
license: Apache-2.0
language: Python
capabilities: [preprocessing, layout, ocr]
last_release: "2.x"
last_release_date: 2024-06
active: true
url: https://github.com/OCR-D
docker: true
status: drafted
last_updated: 2026-05-12
---

# OCR-D

## TL;DR
Modular, DFG-funded framework for historical printed document OCR that wraps many individual tools (Tesseract, kraken, Calamari, Olena) behind standardized METS/PAGE XML interfaces, enabling reproducible pipeline composition.

## What it is / what it does
OCR-D is a coordinated German national initiative for advancing OCR on printed cultural heritage from the 16th to 19th century, coordinated by the Herzog August Library (Wolfenbuttel) and funded by DFG. It defines specifications for tool interoperability rather than implementing a single monolithic pipeline.

Individual "processors" handle stages such as binarization (`ocrd_olena`), deskewing, layout segmentation, text recognition, and post-correction. Each processor reads from and writes to a standardized METS/MODS container with PAGE XML. This means any conformant tool can be swapped in or out. A Python reference implementation (`ocrd` CLI) orchestrates processors. Docker images are provided for most processors.

Primary focus is German historical printed texts, but the framework is technically script-agnostic.

## When to use it
- Building reproducible OCR pipelines for historical printed documents, especially German cultural heritage.
- When interoperability and long-term archival reproducibility are requirements.
- Institutions that need to compose multiple tools (Tesseract, Calamari, kraken) into one managed workflow.

## When NOT to use it
- Handwritten documents — OCR-D focuses on printed material; kraken/eScriptorium is better for HTR.
- Rapid prototyping — the framework overhead may slow iteration vs. calling tools directly.
- Non-European scripts — most pre-trained processor models target Latin-script documents.

## How it connects
- Used by: German state and national libraries for digitization workflows
- Improves on: ad-hoc tool chaining without standardized interfaces
- Datasets: German historical printed corpora, Europeana material
- Related: kraken, calamari, tesseract, olena-scribo

## Notes
OCR-D has direct relevance to Riksarkivet-style digitization pipelines. The `ocrd_olena` binarization processor and `ocrd_kraken` recognition processor are commonly used starting points.

## Sources
- GitHub org: https://github.com/OCR-D
- Project site: https://ocr-d.de/en/about
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-12
