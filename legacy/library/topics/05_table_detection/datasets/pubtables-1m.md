---
type: dataset
name: PubTables-1M
year: 2022
pages: unknown
scripts: [latin]
languages: [English]
annotation_type: [tables]
format: coco
license: open
url: https://github.com/microsoft/table-transformer
url_status: verified
last_checked: 2026-07-05
topics: [table]
priority: high
status: drafted
last_updated: 2026-07-05
---

# PubTables-1M

## TL;DR
Microsoft's 2022 large-scale table dataset with ~948,000 structure-annotated tables and ~575,000 detection examples from PubMed Central — the most detailed public table dataset and training source for Table Transformer.

## What it is / what it does
PubTables-1M was released by Microsoft Research in 2022. It provides approximately 948,000 tables with structure annotations (rows, columns, spanning cells, functional header/data distinction) and approximately 575,000 table detection examples from PubMed Central biomedical articles.

PubTables-1M is the training data behind the Table Transformer (DETR-based model), which achieves ~0.99 mAP on detection. The structure annotations are the most detailed of any public table dataset, covering cell-level bounding boxes, row/column classifications, and spanning cell identification.

## When to use it
- Training or fine-tuning table detection and structure recognition models.
- Baseline comparison using the Table Transformer published results.
- Pre-training table understanding models before fine-tuning on historical table datasets.

## When NOT to use it
- Historical handwritten tables — domain gap is significant; use glosat or finnish-church-records for that.
- Tables with complex visual formatting beyond standard grid structures.
- When non-English tables are needed (dataset is English PubMed only).

## How it connects
- Used by: Table Transformer (DETR-based), table structure recognition benchmarks
- Improves on: TableBank (detection only), SciTSR (smaller, structure only)
- Datasets: complements glosat (historical tables), tablebank (scale, detection)
- Related: tablebank, glosat

## Notes
The Table Transformer trained on PubTables-1M is currently the strongest pre-trained model for table detection/structure recognition transfer. For historical table analysis, fine-tuning Table Transformer on GloSAT or Finnish Church Records is the recommended starting pipeline.

## Sources
- Primary URL: https://github.com/microsoft/table-transformer
- Also on HuggingFace
- Key paper: Smock et al., "PubTables-1M: Towards Comprehensive Table Extraction from Unstructured Documents," 2022.
- Last checked: 2026-07-05
- Originally extracted from: `docs/01_original_prompt/datasets_and_tools.md` §3.2
