# Historical Layout Analysis 2025–2026 (slide deck)

**Deck:** https://claude.ai/artifact/1MkTR8QYz2mb8CsggCua8P (private to the owner unless shared from the page)
**Built:** 2026-11-28 · **Slides:** 32 · **Source files:** `project/` (index `deck.json`, shared styles `deck.css`, one HTML file per slide)

## What it covers

Ten papers from 2025–2026 on layout analysis of historical documents, read in full for leads L-000020 to L-000029:

| Task | Paper | Identifier | Licence | Lead |
| --- | --- | --- | --- | --- |
| Text lines | Systematic review of text line segmentation (Rabaev and Litvak) | doi 10.1007/s10032-025-00526-w | CC BY 4.0 | L-000025 |
| Text lines | FEST competition report, ICDAR 2025 | arXiv 2509.12965 | CC BY 4.0 | L-000027 |
| Text lines | Few-shot, connectivity-aware line segmentation | arXiv 2508.19162 | CC BY-NC-SA 4.0 | L-000028 |
| Text lines | Generalisation of line segmenters | arXiv 2611.24726 | arXiv non-exclusive | L-000020 |
| Text lines and order | Orli | arXiv 2606.04166 | arXiv non-exclusive | L-000021 |
| Regions | Transformer and YOLO detectors on medieval pages | arXiv 2506.20326 | CC BY-SA 4.0 | L-000022 |
| Regions and order | Hierarchical structure of newspaper pages | arXiv 2607.15082 | CC BY 4.0 | L-000023 |
| Segments | TextBite | arXiv 2503.16664 | arXiv non-exclusive | L-000029 |
| Reading order | Armenian newspapers | arXiv 2607.00596 | arXiv non-exclusive | L-000024 |
| Tables | TableVision | arXiv 2610.17448 | CC BY 4.0 | L-000026 |

arXiv licences were read from each abstract page on 2026-11-28. The review's licence was read on the article page and at Crossref.

## Outline

1. Cover, the four tasks, timeline, the headline number of each paper
2. Text lines: the review (facts, its method tree, the numbers it quotes), then FEST, the few-shot method, the generalisation study and Orli
3. Page structure: detectors on medieval pages, newspapers, TextBite, Armenian reading order, TableVision
4. What the numbers cannot show yet, what is queued, sources

Each paper has a facts-and-numbers slide, then a how-it-works diagram or the paper's own figures where its licence allows.

## Rules followed

- Every statement and number comes from the paper cards in `cards/` and the rows in `results/results.csv` (r-0072 to r-0188). Each slide's footer names the table or section.
- All numbers are as reported by the authors. None has been reproduced. The numbers on the "before 2025" slide are quoted by the review from earlier papers and were not checked in those papers.
- The review's published version was read through a fetch tool; its open preprint was read directly. The card marks which lines rest on which.
- The "how it works" diagrams are drawn for this deck from the cards.
- Nine original figures are reproduced from the five CC BY or CC BY-SA papers, each credited on its slide. The files are in `figures/`:

  | File | Source | Change |
  | --- | --- | --- |
  | `fest-fig1.jpg`, `fest-fig5.jpg` | Figures 1 and 5 of Zottin et al., arXiv 2509.12965 | Converted to JPEG |
  | `codicology-fig1.jpg` | Figure 1 of Torres Aguilar, arXiv 2506.20326 (CC BY-SA 4.0) | Resized, converted to JPEG |
  | `newspapers-fig1.jpg` | Figure 1 of Mocaër et al., arXiv 2607.15082 | Converted to JPEG |
  | `newspapers-fig2.jpg` | Figure 2 of the same paper | Resized, converted to JPEG |
  | `newspapers-fig3.png` | Figure 3 of the same paper | None |
  | `tablevision-fig1.png` | Figure 1 of Zhou and Snyder, arXiv 2610.17448 | None |
  | `review-fig3.png`, `review-fig7.png` | Figures 3 and 7 of Rabaev and Litvak, IJDAR 29(1), doi 10.1007/s10032-025-00526-w | None |

  Downloaded on 2026-11-28 from each paper's arXiv HTML version, and from the publisher's image server for the review.
- No figure is taken from the other five papers: four are under arXiv's non-exclusive licence and one is non-commercial.
- Page numbers come from a CSS counter in `deck.css`, so slides can be added without renumbering.
- No speaker notes: the slides carry the content.

## Updating

Edit a file under `project/`, then publish only the changed files to the deck URL (Artifact tool, `root` = this folder). Send `project/deck.json` only when slides are added, removed or reordered.
