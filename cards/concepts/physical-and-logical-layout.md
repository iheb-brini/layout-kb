---
id: concept/physical-and-logical-layout
type: concept
title: Physical vs logical layout analysis
aliases: ["physical layout", "logical layout", "physical structure analysis", "logical structure analysis", "geometric vs logical layout"]
blocks: [B0]
status: verified
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Abstract p. 109:1, Sec. 1 p. 109:2, Sec. 2.2 p. 109:4. Read 2026-12-19."
  - url: https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub2003015.pdf   # s2
    where: "paper/doi-10-1117-12-476326 (Mao, Rosenfeld & Kanungo 2003, Proc. SPIE 5010), author PDF hosted by NLM LHNCBC, 11 PDF pages, locations are PDF pages: Abstract and Sec. 1 p. 1, Sec. 2 p. 2 (page corrected by curator L-000089), Sec. 3 p. 3, Sec. 5 p. 7. Read 2026-12-19."
  - url: https://web.archive.org/web/20201230134730id_/https://tev.fbk.eu/sites/tev.fbk.eu/files/doclayout_itc-irst-tr9703-09.pdf   # s3
    where: "paper/s2-10885035 (Cattoni, Coianiz, Messelodi, Modena, ITC-irst TR9703-09, January 1998), Wayback PDF: Sec. 1 p. 2, Sec. 2 pp. 3-5, Sec. 7 pp. 48-49. Printed page numbers (printed p. N = PDF p. N+1). Read 2026-12-19. Secondary source (review)."
  - url: https://web.archive.org/web/20160408210141id_/http://haralick.org/conferences/geometric_logical.pdf   # s4
    where: "paper/doi-10-1109-cvpr-1994-323855 (Haralick, CVPR 1994, pp. 385-390), Wayback copy of the author scan, image only, sha256 7ff84c31...b0a5; locations are PDF pages 1-6 (no printed page numbers). Read 2026-12-19 (added by L-000101)."
links: [paper/doi-10-1145-3355610, concept/layout-analysis-strategy, concept/page-xml, paper/doi-10-1117-12-476326, paper/s2-10885035, paper/doi-10-1109-cvpr-1994-323855]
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

## Note added 2026-12-19 (scout, L-000041): Mao, Rosenfeld & Kanungo 2003

- Physical components named: pages, columns, paragraphs, text lines, words, tables, figures, halftones (Sec. 1, p. 1) [s2]
- Logical components named: titles, authors, affiliations, abstracts, sections (Sec. 1, p. 1) [s2]
- A document can be split into a hierarchy of physical components, a hierarchy of logical components, or both (Sec. 1, p. 1) [s2]
- The order and containment relations among physical or logical components can be described by an ordered tree and modeled by a tree grammar (Abstract, p. 1) [s2]
- Physical layout can be represented by style parameters (sizes of and gaps between characters, words, lines, zones), by rule-derived trees, or by formal grammars (Sec. 2, p. 2) [s2]
- Logical structure can be represented by logical labels on physical components (no relations between them), or by trees from rules or formal grammars (Sec. 3, p. 3) [s2]
- The survey states that much logical structure work assumes physical layout analysis is already done (Sec. 5, p. 7) [s2]

## Note from paper/s2-10885035 (scout, L-000073, 2026-12-19)

- Cattoni et al. 1998 use 'geometric layout analysis' for the physical side: a hierarchical description of classified homogeneous blocks and their spatial relations, at several levels of detail (Sec. 2, p. 3) [s3]
- Logical layout analysis assigns logical roles (titles, paragraphs, captions, headings) and relations such as hierarchy, caption-to-figure references and reading order, usually against an a priori model (Sec. 1, p. 2; Sec. 7, p. 48) [s3]
- They state the two are not well separated: some geometric ambiguities can be resolved only at the logical level, and approaches exist where segmentation and classification run together (Sec. 1, p. 3; Sec. 7, p. 49) [s3]

## Note from paper/doi-10-1109-cvpr-1994-323855 (scout, L-000101, 2026-12-19)

- Haralick 1994 defines a geometric page layout as "a specification of the geometry of the maximal homogeneous regions and the spatial relations of these regions" (Sec. 2, PDF p. 1) [s4]
- Formally Φ = (R, S): regions R = (T, θ), a type plus a parameter vector that may carry uncertainty; S ⊆ R × R × L a labelled spatial relation, e.g. inside of, mutually exclusive of, overlapping with (Sec. 2, PDF pp. 1-2; Table 1, PDF p. 2) [s4]
- A region is homogeneous if all its area is of one type, and each text line lies entirely within some text region (Sec. 2, PDF p. 1) [s4]
- Logical page structure: page classification, functional labels for each block, and read order of text blocks (Sec. 3, PDF p. 4) [s4]
