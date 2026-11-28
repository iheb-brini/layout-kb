---
type: dataset
name: TableBank
year: 2019
pages: 417234
scripts: [latin]
languages: [English]
annotation_type: [tables]
format: coco
license: open
url: https://github.com/doc-analysis/TableBank
url_status: verified
last_checked: 2026-07-05
topics: [table]
priority: medium
status: drafted
last_updated: 2026-07-05
---

# TableBank

## TL;DR
A 2019 large-scale table detection dataset with 417,000+ document images auto-annotated from Word/LaTeX sources — detection only, no structure recognition.

## What it is / what it does
TableBank was released in 2019 by researchers from Beijing Academy of AI and Microsoft. It contains 417,234 document images with table bounding box annotations: 145,000 from Word documents and 253,000 from LaTeX papers. Annotations were automatically extracted from source document metadata.

TableBank provides only table detection (where is the table on the page?) but not table structure recognition (what are the rows, columns, and cells?). The large scale makes it useful for pre-training detection models, but the detection-only annotation limits downstream utility compared to PubTables-1M.

Known best result: ~0.97 F1 for table detection with DETR-based models.

## When to use it
- Training or pre-training table detection models (bounding box level).
- Large-scale table detection benchmarking.
- Augmenting training data when combined with PubTables-1M for structure recognition.

## When NOT to use it
- Table structure recognition — no cell/row/column annotations.
- Historical documents — purely modern Word/LaTeX sources.
- When annotation precision is critical — auto-generated from source metadata.

## How it connects
- Used by: table detection benchmarks, DETR-based table detectors
- Improves on: earlier small-scale table datasets (ICDAR 2013)
- Datasets: complemented by pubtables-1m (adds structure), glosat (historical tables)
- Related: pubtables-1m, glosat

## Notes
TableBank and PubTables-1M together cover the modern table detection+structure recognition pipeline. For historical document tables, both are useful as pre-training sources before fine-tuning on GloSAT or Finnish Church Records.

## Sources
- Primary URL: https://github.com/doc-analysis/TableBank
- Key paper: Li et al., "TableBank: A Benchmark Dataset for Table Detection and Recognition," 2019.
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md` §3.1
