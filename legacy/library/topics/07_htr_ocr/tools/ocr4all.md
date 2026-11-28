---
type: tool
name: OCR4all
license: MIT
language: Java
capabilities: [preprocessing, layout, ocr]
last_release: "unknown"
last_release_date: 2024-01
active: true
url: https://github.com/OCR4all/OCR4all
docker: true
status: drafted
last_updated: 2026-05-12
---

# OCR4all

## TL;DR
Web-based end-to-end OCR workflow for historical printed books (University of Wurzburg) that integrates OCRopus preprocessing, LAREX layout segmentation, and Calamari recognition into a single GUI accessible to non-technical users.

## What it is / what it does
OCR4all is an open-source web application developed at the University of Wurzburg by Christian Reul and colleagues. It provides a complete OCR workflow for historical printed documents through a browser-based interface, removing the need for command-line expertise.

The pipeline stages are: preprocessing (OCRopus-based binarization and deskewing), region segmentation (LAREX), text line segmentation, ground truth production, and OCR recognition (Calamari). Each stage is interactive and correctable, allowing users to review and fix automatic results before proceeding. PAGE XML is used throughout. Docker deployment is available for institutional setups.

## When to use it
- Digitizing historical printed books with limited technical expertise in the workflow team.
- Institutions that need a self-hostable, open-source alternative to commercial OCR platforms for historical documents.
- Historical German printed documents (incunabula, early modern prints) — the primary design target.
- When a complete integrated pipeline with human-in-the-loop quality control is preferred.

## When NOT to use it
- Handwritten documents — the OCRopus/LAREX/Calamari stack is designed for printed text; use eScriptorium+kraken for HTR.
- Fully automated batch processing at scale without human review — OCR4all's strength is interactive correction.
- Non-European scripts or non-Latin alphabets — the toolchain has limited support for these.

## How it connects
- Used by: University of Wurzburg digital humanities projects, German historical digitization initiatives
- Related: larex (layout module), calamari (recognition module), ocropus (preprocessing module), ocr-d

## Notes
MIT license is permissive — more liberal than the GPL licenses of its component tools (LAREX is GPL-2.0). OCR4all has become the reference system for German historical printed book OCR, comparable to eScriptorium's role for handwritten documents. OCR4all v2 is in development as a more modular successor.

## Sources
- Repo: https://github.com/OCR4all/OCR4all
- Website: https://www.ocr4all.org/
- Originally extracted from: `docs/02_classical_methods/tools_and_repos.md`
- Last checked: 2026-05-12
