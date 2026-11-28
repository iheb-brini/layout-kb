---
type: method
name: Whitespace Rectangle Analysis
family: classical_top_down
task: [layout]
year_introduced: 2002
authors: [Breuel]
key_paper: breuel-2003-whitespace
code: []
status: drafted
last_updated: 2026-05-12
---

# Whitespace Rectangle Analysis

## TL;DR
Identifies the largest maximal empty (white) rectangles on a document page to locate column gutters and paragraph separators; a globally optimal, geometry-based layout analysis method by Breuel (2002–2003).

## What it is / what it does
Breuel's whitespace analysis represents document layout through the detection of maximal empty rectangles on the page. The core insight is that major structural features — column gutters, paragraph separations, margins — correspond to large contiguous whitespace regions. By finding the globally maximal non-overlapping whitespace rectangles whose parameters (location, width, height, and optionally orientation) fall within specified ranges, the algorithm identifies the separators that partition the page into content blocks.

The 2002 paper ("Two Geometric Algorithms for Layout Analysis") introduced efficient sweep-line algorithms for finding this cover. The 2003 extension generalised the approach to arbitrary orientations, enabling analysis of skewed documents without prior deskewing. Identified whitespace rectangles serve as separators; regions between them correspond to text blocks, figures, or other content.

The method returns globally optimal solutions — no local-search heuristics. It is conceptually related to XY-cut but more flexible because separators need not span the full width or height of the page.

## When to use it
- Documents with clear whitespace separation between columns or regions.
- Skewed documents where the arbitrary-orientation variant can bypass deskewing.
- As a strong classical baseline before DL methods.
- When a globally optimal, parameter-free separator solution is desired.

## When NOT to use it
- Documents with tight interlinear glosses or no clear whitespace gutters.
- Dense historical manuscripts where ink nearly fills every region.
- Very noisy scans where spurious foreground pixels fragment whitespace.
- When computational cost is a constraint (higher than XY-cut).

## How it connects
- Improves on: xy-cut (more flexible, handles non-full-span separators)
- Related: rlsa (smearing-based block finding, complementary approach), tab-stop (also finds column structure)
- Datasets: Shafait et al. (2008) UW-III benchmark; whitespace method ranked among top 3 performers

## Notes
For Arabic manuscripts with dense interlinear commentary, whitespace is minimal and this method will underperform. The arbitrary-orientation extension is interesting for slightly rotated document scans, which is common in digitisation workflows.

## Sources
- Breuel, T.M. (2002). "Two Geometric Algorithms for Layout Analysis." DAS 2002, pp. 188–199.
- Breuel, T.M. (2003). "An Algorithm for Finding Maximal Whitespace Rectangles at Arbitrary Orientations for Document Layout Analysis." ICDAR 2003, pp. 66–70.
- Last checked: 2026-05-12
- Originally extracted from: `docs/02_classical_methods/layout_analysis_methods.md`
