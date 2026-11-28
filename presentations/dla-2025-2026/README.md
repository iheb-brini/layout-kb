# Layout Analysis 2025–2026 (slide deck)

**Deck:** https://claude.ai/artifact/2nKDH58xtMGiF85i4VbxHe (private to the owner unless shared from the page)
**Built:** 2026-11-28 · **Slides:** 24 · **Source files:** `project/` (index `deck.json`, shared styles `deck.css`, one HTML file per slide)

## What it covers

Eight papers from 2025–2026 that report competitive layout-analysis results, read in full for leads L-000012 to L-000019:

| Family | Paper | arXiv | arXiv licence |
| --- | --- | --- | --- |
| Detector | PP-DocLayout | 2503.17213 | CC BY 4.0 |
| Detector | Docling layout models ("heron") | 2509.11720 | CC BY 4.0 |
| Detector | HybriDLA | 2511.19919 | arXiv non-exclusive |
| Detector | DocLayout-YOLO, second paper | 2610.28171 | CC BY 4.0 |
| Parser | MinerU2.5 | 2509.22186 | arXiv non-exclusive |
| Parser | PaddleOCR-VL | 2510.14528 | CC BY 4.0 |
| Parser | dots.ocr | 2512.02498 | arXiv non-exclusive |
| Parser | GLM-OCR | 2603.10910 | CC BY 4.0 |

Licences were read from each paper's arXiv abstract page on 2026-11-28.

## Outline

1. Cover, the two families, timeline
2. Detectors: comparison table, then two slides per paper (facts and numbers; how it works)
3. Parsers: comparison table, then two slides per paper
4. What cannot be compared yet, what is queued, sources

## Rules followed

- Every statement and number comes from the paper cards in `cards/` and the rows in `results/results.csv` (r-0001 to r-0071). Each slide's footer names the table or section.
- All numbers are as reported by the authors. None has been reproduced.
- The "how it works" diagrams are drawn for this deck from the cards. No figure is copied from a paper. Only the five CC BY papers above would allow reuse of their figures, with attribution.
- No speaker notes: the slides carry the content.

## Updating

Edit a file under `project/`, then publish only the changed files to the deck URL (Artifact tool, `root` = this folder). Send `project/deck.json` only when slides are added, removed or reordered.
