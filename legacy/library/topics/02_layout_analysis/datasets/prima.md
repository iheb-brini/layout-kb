---
type: dataset
name: PRImA Dataset
year: 2009
pages: 500
scripts: [latin]
languages: [English]
annotation_type: [regions, reading_order]
format: page_xml
license: open
url: https://www.primaresearch.org/datasets/
url_status: verified
last_checked: 2026-07-05
topics: [layout_analysis]
priority: high
status: drafted
last_updated: 2026-07-05
---

# PRImA Dataset

## TL;DR
The foundational document layout dataset that defined PAGE XML and established evaluation methodology; ~500 pages with fine-grained region typing including reading order, spanning magazines, technical articles, and some historical documents.

## What it is / what it does
The PRImA Dataset was created by Apostolos Antonacopoulos' group at the University of Salford (PRImA Research Lab) with the first release in 2009 and updates through 2019. It contains approximately 500 pages across multiple sub-datasets covering contemporary magazines, technical articles, and some historical documents.

PRImA's unique contribution is the PAGE XML format it introduced — the de facto standard for document layout annotation that is now used by DIVA-HisDB, cBAD, BADAM, and most European historical document projects. Annotations are exceptionally fine-grained: text regions are typed (paragraph, heading, caption, footnote), reading order is encoded, and separators, tables, and image regions are distinguished. The PRImA evaluation tools and metrics became the standard for the field.

Used in the ICDAR 2009, 2013, 2017, and 2019 (RDCL) page segmentation competitions.

## When to use it
- Understanding PAGE XML format and fine-grained region typing conventions.
- Benchmarking historical document layout evaluation methodology.
- Combined with historical document data for transfer learning pipelines.

## When NOT to use it
- Large-scale training — 500 pages is too small for modern deep learning from scratch.
- When COCO-format annotations are required (PAGE XML format only).
- Arabic or non-Latin scripts.

## How it connects
- Used by: PRImA evaluation framework, ICDAR competitions, Mask R-CNN benchmarks
- Improves on: earlier ICDAR page segmentation datasets (more categories, more detail)
- Datasets: inspired diva-hisdb PAGE XML usage; complemented by publaynet/doclaynet (scale)
- Related: publaynet, doclaynet, diva-hisdb

## Notes
PRImA is primarily significant as the historical origin of PAGE XML and evaluation methodology rather than as a training dataset. The evaluation tools remain in active use. The RASM2018 dataset for Arabic manuscripts was also released by PRImA, demonstrating the lab's scope.

## Sources
- Primary URL: https://www.primaresearch.org/datasets/
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md` §2.3
