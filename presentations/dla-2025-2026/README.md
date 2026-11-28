# Layout Analysis 2025–2026 (slide deck)

**Deck:** https://claude.ai/artifact/2nKDH58xtMGiF85i4VbxHe (private to the owner unless shared from the page)
**Built:** 2026-11-28 · **Slides:** 31 · **Source files:** `project/` (index `deck.json`, shared styles `deck.css`, one HTML file per slide)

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
2. Detectors: comparison table, then per paper: facts and numbers, a how-it-works diagram, and the paper's own figure where its licence allows
3. Parsers: comparison table, then the same slides per paper
4. What cannot be compared yet, what is queued, sources

## Rules followed

- Every statement and number comes from the paper cards in `cards/` and the rows in `results/results.csv` (r-0001 to r-0071). Each slide's footer names the table or section.
- All numbers are as reported by the authors. None has been reproduced.
- The "how it works" diagrams are drawn for this deck from the cards.
- Seven original figures are reproduced, unmodified, from the five CC BY 4.0 papers, each credited on its slide. The files are in `figures/`:

  | File | Source |
  | --- | --- |
  | `pp-doclayout-fig2.png` | Figure 2 of Sun et al., arXiv 2503.17213v1 |
  | `heron-fig1.png` | Figure 1 of Livathinos et al., arXiv 2509.11720v1 |
  | `paddleocr-vl-fig2.png`, `paddleocr-vl-fig3.png` | Figures 2 and 3 of Cui et al., arXiv 2510.14528v4 |
  | `glm-ocr-fig2.png` | Figure 2 of Duan et al., arXiv 2603.10910v2 |
  | `doclayout-yolo-fig2.png`, `doclayout-yolo-fig4.png` | Figures 2 and 4 of Zhao et al., arXiv 2610.28171v1 |

  Downloaded from each paper's arXiv HTML version on 2026-11-28.
- No figure is taken from MinerU2.5, HybriDLA or dots.ocr: their arXiv licence does not allow reuse.
- Page numbers come from a CSS counter in `deck.css`, so slides can be added without renumbering.
- No speaker notes: the slides carry the content.

## Updating

Edit a file under `project/`, then publish only the changed files to the deck URL (Artifact tool, `root` = this folder). Send `project/deck.json` only when slides are added, removed or reordered.
