---
type: tool
name: PRImA Tools (Aletheia + PAGE Libraries)
license: restricted
language: Java
capabilities: [layout]
last_release: "Aletheia 3.0"
last_release_date: 2023-01
active: true
url: https://www.primaresearch.org/tools
docker: false
status: drafted
last_updated: 2026-05-12
---

# PRImA Tools (Aletheia + PAGE Libraries)

## TL;DR
PRImA Research Lab's suite of ground-truth annotation (Aletheia), evaluation, and PAGE XML format tools; the de facto standard for document layout evaluation in ICDAR competitions since 2003.

## What it is / what it does
The PRImA Research Lab at the University of Salford develops tools that have become the infrastructure standard for document layout ground-truthing and evaluation. The suite includes:

- **Aletheia:** Advanced GUI system for document layout and text ground-truthing. Provides region-level annotation (text, image, table, separator), text line/word-level annotation, transcription, automated assistance tools, and PAGE XML 2010 export. Free for research use (not open source). Primarily Windows, with Java-based components. Aletheia 3.0 is the latest major version.
- **Performance Evaluation Tools:** Framework for evaluating layout analysis methods using interval-based geometric region representation. Supports region, text line, word, and reading order evaluation. Used in all ICDAR page segmentation competitions (2003-2017+, RDCL series).
- **PAGE XML Format and Libraries:** The PAGE (Page Analysis and Ground-truth Elements) XML format is a hierarchical schema for representing page content: page → region → text line → word → glyph, with polygon boundaries and reading order. Java and C++ libraries are available.

## When to use it
- Creating PAGE XML ground truth for historical document datasets (Aletheia).
- Evaluating layout analysis methods using the standard ICDAR metrics (evaluation tools).
- Any project that produces or consumes PAGE XML (format libraries).

## When NOT to use it
- Open-source-only environments — Aletheia is proprietary (free for research only).
- Linux-primary workflows — Aletheia runs best on Windows.
- When JSON/COCO output is required — PRImA tools target PAGE XML exclusively.

## How it connects
- Used by: most ICDAR layout competition participants (evaluation tools)
- Related: kraken (PAGE XML producer), dhsegment-torch (PAGE XML training data consumer), ocr-d (PAGE XML ecosystem)
- Datasets: PRImA dataset (created with these tools)

## Notes
The PAGE XML format created by PRImA has become the universal annotation standard for historical document layout analysis. Apostolos Antonacopoulos (PRImA group lead) organized the ICDAR page segmentation competition series. The Aletheia web viewer (`https://github.com/PRImA-Research-Lab/prima-aletheia-web`) is open source, unlike the desktop application.

## Sources
- PRImA tools: https://www.primaresearch.org/tools
- Aletheia: https://www.primaresearch.org/tools/aletheia
- PAGE format paper: https://www.researchgate.net/publication/220931202
- Originally extracted from: `docs/02_classical_methods/tools_and_repos.md`
- Last checked: 2026-05-12
