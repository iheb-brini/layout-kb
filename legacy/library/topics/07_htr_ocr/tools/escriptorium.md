---
type: tool
name: eScriptorium
license: CECILL-C
language: Python
capabilities: [layout, text_line, htr, ocr]
last_release: "unknown"
last_release_date: 2025-01
active: true
url: https://gitlab.com/scripta/escriptorium
docker: true
status: drafted
last_updated: 2026-05-12
---

# eScriptorium

## TL;DR
Web-based annotation and HTR platform built on Django that uses kraken as its segmentation and recognition backend; the recommended production frontend for historical document transcription workflows.

## What it is / what it does
eScriptorium is a collaborative web application developed by the SCRIPTA project at PSL (Paris Sciences & Lettres). It provides a browser-based interface for uploading document images, running automatic segmentation and HTR via kraken, manually correcting results, and exporting to PAGE XML or ALTO XML.

Users can manage projects, invite collaborators, train kraken models directly from corrected annotations, and maintain version history of transcriptions. The tool supports right-to-left reading direction (Arabic, Hebrew) because kraken does.

Docker deployment is available, enabling self-hosted institutional installations. Public instances are also operated by several research groups.

## When to use it
- When building a collaborative annotation and HTR workflow on historical documents.
- As the recommended frontend when kraken is the chosen engine.
- For institutions that need a self-hostable, open-source alternative to Transkribus.
- When PAGE XML interoperability throughout the pipeline is required.

## When NOT to use it
- Purely programmatic/batch processing without human-in-the-loop — use kraken CLI directly.
- When non-kraken recognition engines (e.g. Calamari) are required without customization.

## How it connects
- Used by: SCRIPTA/PSL, various European digital humanities projects
- Improves on: Transkribus (open-source, self-hostable alternative)
- Datasets: compatible with any PAGE XML annotated dataset
- Related: kraken, transkribus, ocr-d

## Notes
Strong LTU relevance: the recommended platform for production historical document HTR in the kraken ecosystem. CeCILL-C license is functionally similar to LGPL — compatible with most research and institutional deployments.

## Sources
- Repo: https://gitlab.com/scripta/escriptorium
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md`
- Last checked: 2026-05-12
