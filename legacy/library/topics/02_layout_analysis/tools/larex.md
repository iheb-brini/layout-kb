---
type: tool
name: LAREX
license: GPL-2.0
language: Java
capabilities: [layout]
last_release: "unknown"
last_release_date: 2024-01
active: true
url: https://github.com/OCR4all/LAREX
docker: true
status: drafted
last_updated: 2026-05-12
---

# LAREX

## TL;DR
Semi-automatic, rule-based layout analysis and region extraction tool for early printed books from University of Wurzburg; reduces annotation time from ~39 to ~8 hours and is the layout segmentation step in the OCR4all pipeline.

## What it is / what it does
LAREX (Layout Analysis and Region Extraction) was developed at the University of Wurzburg by Christian Reul and Uwe Springmann. It uses a rule-based connected components approach for layout segmentation, based on two assumptions: (1) related characters/words/lines are spatially closer than unrelated ones, and (2) pages within the same book share similar layouts.

The tool provides an interactive web interface where users can correct automatic segmentation results with minimal effort. It supports fine-grained region classification (body text, heading, marginalia, images) and reading order specification, outputting PAGE XML for downstream OCR. LAREX is the layout analysis component of the OCR4all pipeline.

Published in a 2017 paper (arXiv:1701.07396), the tool demonstrated annotation time reduction from approximately 39 hours to 8 hours on test collections.

## When to use it
- Layout segmentation of early printed books (incunabula, 15th-18th century prints).
- Institutions using OCR4all as their historical printed document OCR pipeline.
- When semi-automatic, user-correctable layout annotation is preferred over fully automatic (lower error propagation).
- When PAGE XML output is required for downstream Calamari recognition.

## When NOT to use it
- Handwritten documents — connected component heuristics break on cursive script.
- Complex layouts with heavily overlapping text regions (marginalia + main text dense documents).
- When a fully automatic pipeline without human-in-the-loop is required.

## How it connects
- Used by: ocr4all (LAREX is the layout analysis module)
- Related: ocropus (historical predecessor in OCR4all's lineage), calamari (downstream recognition), prima-tools (evaluation standard)
- Datasets: historical German printed books (primary use case)

## Notes
LAREX + OCR4all is the Wurzburg group's recommended stack for historical German printed documents. The rule-based approach is more interpretable and correctable than deep learning alternatives, which matters for archival workflows where trust and explainability are priorities.

## Sources
- Repo: https://github.com/OCR4all/LAREX
- Paper: https://arxiv.org/abs/1701.07396
- Originally extracted from: `docs/02_classical_methods/tools_and_repos.md`
- Last checked: 2026-05-12
