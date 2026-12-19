---
id: concept/physical-and-logical-layout
type: concept
title: Physical vs logical layout analysis
aliases: ["physical layout", "logical layout", "physical structure analysis", "logical structure analysis", "geometric vs logical layout"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Abstract p. 109:1, Sec. 1 p. 109:2, Sec. 2.2 p. 109:4. Read 2026-12-19."
links: [paper/doi-10-1145-3355610, concept/layout-analysis-strategy, concept/page-xml]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from one survey (scout, L-000002); primary papers that introduced the distinction should append their own definitions [s1]

## Definition

- DLA has two main tasks, physical and logical analysis (Sec. 2.2, p. 109:4) [s1]
- Physical analysis detects the document structure and finds the boundaries of its homogeneous regions (Sec. 2.2, p. 109:4) [s1]
- Logical analysis labels the detected regions as document elements such as figures, headings, paragraphs, logos and signatures (Sec. 2.2, p. 109:4) [s1]
- The same survey also defines DLA as detecting and annotating the physical structure, and as identifying homogeneous blocks and determining their relationships (Abstract, p. 109:1) [s1]

## Why it matters for layout

- Physical-analysis evaluation matches segmented against ground-truth entities at pixel or region level (Sec. 2.2, p. 109:4) [s1]
- The survey itself covers physical structure analysis only (Sec. 1, p. 109:2) [s1]

## Related methods / metrics

- `concept/layout-analysis-strategy`, `metric/match-table-f-measure`, `metric/frequency-weighted-iou`, `metric/prima-measure` (Sec. 2.2, p. 109:4; Sec. 5.2, pp. 109:24-109:27) [s1]

## Canonical sources

- BinMakhashen & Mahmoud 2019, "Document Layout Analysis: A Comprehensive Survey" (p. 109:1) [s1]
