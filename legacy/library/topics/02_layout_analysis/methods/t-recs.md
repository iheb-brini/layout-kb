---
type: method
name: T-Recs (Table Recognition System)
family: classical_bottom_up
task: [layout, table]
year_introduced: 1998
authors: [Kieninger, Dengel]
key_paper: ""
code: []
status: drafted
last_updated: 2026-05-12
---

# T-Recs (Table Recognition System)

## TL;DR
A bottom-up table structure recognition system by Kieninger and Dengel (1998) that groups OCR word bounding boxes by vertical overlap and horizontal proximity to reconstruct table grids without requiring ruling lines.

## What it is / what it does
T-Recs takes a bottom-up approach to table structure recognition, operating on word-level bounding boxes typically obtained from an OCR engine. It uses vertical overlap analysis: word segments that share vertical extent are grouped into columns, and horizontal proximity identifies rows. This produces a tile structure representing the tabular grid.

The tile structure is then analysed to detect row-spanning and column-spanning cells, as well as sparse tables with many empty cells. The system is designed to be domain-independent and language-independent, and can operate on documents with or without ruling lines. This makes it distinctive compared to methods that rely on detected rule lines to define table structure.

## When to use it
- Tables without ruling lines where geometry alone must define structure.
- Language/domain-agnostic table extraction in OCR pipelines.
- Documents where word-level bounding boxes are available from OCR output.
- Sparse tables with many empty cells.

## When NOT to use it
- Full-page layout analysis beyond table regions (T-Recs is table-specific).
- Documents where OCR word detection is unreliable (e.g., degraded historical manuscripts).
- Tables with heavily nested or overlapping sub-structures.
- When ruling lines are available and more reliable than spatial alignment.

## How it connects
- Related: whitespace-rectangles (Breuel also detects column/row separators geometrically), tab-stop (column detection by alignment)
- Datasets: evaluated on documents from the UW document database in original papers

## Notes
T-Recs targets well-typed modern documents; its reliance on high-quality OCR word boxes makes it unsuitable for historical Arabic manuscripts without a reliable preprocessing pipeline. Historically important as an early domain-independent table method.

## Sources
- Kieninger, T.G. (1998). "Table Structure Recognition Based on Robust Block Segmentation." SPIE 3305, pp. 22–32.
- Kieninger, T.G. & Dengel, A. (1998). "The T-Recs Table Recognition and Analysis System." DAS 1998, LNCS 1655, pp. 255–269.
- Last checked: 2026-05-12
- Originally extracted from: `docs/02_classical_methods/layout_analysis_methods.md`
