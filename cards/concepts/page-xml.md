---
id: concept/page-xml
type: concept
title: PAGE XML (Page Analysis and Ground-truth Elements)
aliases: ["PAGE format", "PAGE-XML", "PRImA ground-truth format"]
blocks: [B0]
status: verified
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Dataset.pdf   # s1
    where: "paper/doi-10-1109-icdar-2009-271, authors' copy: Sec. 2.2 p. 297, Sec. 2.4 pp. 298-299, refs [7]-[9] p. 300. Read 2026-12-19."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2011_Clausner_PerformanceEvaluation.pdf   # s2
    where: "paper/doi-10-1109-icdar-2011-282, authors' copy: Sec. II p. 1405, Sec. III.B p. 1405, Sec. III.E p. 1406, Sec. VI p. 1408. Read 2026-12-19."
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s3
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019 survey), publisher PDF via Wayback: Sec. 2.2 p. 109:5, Sec. 5.1 p. 109:24, ref [119] p. 109:34. Read 2026-12-19. Secondary source."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf   # s4
    where: "paper/doi-10-1109-icdar-2009-275 (ICDAR2009 PSC report), authors' copy: Sec. 3 p. 1371, ref. [5] p. 1374. Read 2026-12-19 (scout, L-000037)."
links: [paper/doi-10-1109-icdar-2009-271, dataset/prima-lad, paper/doi-10-1007-11669487-27, paper/doi-10-1109-icdar-2011-282, metric/prima-measure, paper/doi-10-1145-3355610, paper/doi-10-1109-icdar-2009-275]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a dataset paper that uses the format (scout, L-000032); the format framework paper is queued as lead L-000006, which should append to this card [s1]

## Definition

- An XML format for page content ground truth, specified by an XML Schema that is part of the PAGE (Page Analysis and Ground truth Elements) image representation framework (Sec. 2.4, p. 299) [s1]
- First proposed in ref. [7] (Antonacopoulos, Karatzas, Bridson, DAS 2006) and "since then further extended" (Sec. 2.2, p. 297; ref. [7], p. 300) [s1]
- Schema location given in 2009: http://schema.primaresearch.org/PAGE/ (ref. [9], p. 300) [s1]
- Region types in the 2009 version: text, image, line drawing, graphic, table, chart, separator, maths, noise, frame (Sec. 2.4, p. 298) [s1]
- Hierarchy: regions, then text lines, words and glyphs (Sec. 2.4, p. 298) [s1]
- Each region outline is an isothetic polygon (only horizontal and vertical edges); a rectangle is the special case (Sec. 2.4, p. 298) [s1]
- Region metadata, e.g. for text: language, font, reading direction, text colour, background colour, logical label such as heading, paragraph, caption, footer (Sec. 2.4, pp. 298-299) [s1]
- Reading order and region relations are expressed through groups, ordered or unordered, which may be nested (Sec. 2.4, p. 299) [s1]

## Why it matters for layout

- It carries polygons, hierarchy, logical labels and reading order in one file, which the authors say goes beyond formats such as ALTO for representing and evaluating layout analysis results (Sec. 2.4, p. 298) [s1]
- The authors say it is "in general" compatible with ALTO (Sec. 2.4, p. 298) [s1]

## Related

- Datasets: `dataset/prima-lad` (Sec. 2.4, p. 298) [s1]
- Tools: Aletheia writes ground truth in this format (Sec. 3.2, p. 300) [s1]

## Canonical sources

- `paper/doi-10-1109-icdar-2009-271` (this card's source; uses the format) [s1]
- Antonacopoulos, Karatzas, Bridson 2006, 7th IAPR International Workshop on Document Analysis Systems, Springer, pp. 302-311 (ref. [7], p. 300) [s1]

## Added 2026-12-19 (scout, L-000035)

- In the 2011 description, region outlines are polygons; text regions have text lines, words and glyphs below them; the format supports text content for GT and OCR results, flexible reading order, region layers and region hierarchies (Sec. II, p. 1405) [s2]
- Reading order is defined hierarchically between text regions with ordered and unordered groups, which `metric/prima-measure` evaluates (Sec. III.B, p. 1405) [s2]
- An XML schema for evaluation profiles and evaluation results was added to the PAGE format framework (Sec. III.E, p. 1406) [s2]
- Layers and nested regions are "already part of" the GT and result schema in 2011, but not yet supported by the evaluation tool (Sec. VI, p. 1408) [s2]

## Note from paper/doi-10-1145-3355610 (scout, L-000002, 2026-12-19)

- A 2019 survey names the PAGE framework (Pletschacher & Antonacopoulos [119]) as an effort to define a standard representation for all DLA results; ground truth and segmentation results are XML files describing image borders, layout structure, page content, geometric distortions/corrections and binarization (Sec. 2.2, p. 109:5) [s3]
- Ref [119] as printed: Pletschacher & Antonacopoulos 2010, "The PAGE (page analysis and ground-truth elements) format framework", ICPR 2010, pp. 257-260 (ref [119], p. 109:34) [s3]
- Datasets the survey lists with PAGE ground truth: PRImA (Sec. 5.1, p. 109:24) and OHG, 596 historical pages (Sec. 5.1, p. 109:24) [s3]

## Note from paper/doi-10-1109-icdar-2009-275 (scout, L-000037, 2026-12-19)

- Used as the ground-truth format of the ICDAR2009 Page Segmentation Competition, described as "a new XML Schema" of the PAGE framework (Sec. 3, p. 1371) [s4]
- Each region outline is an isothetic polygon (horizontal and vertical edges only); text regions carry language, font, reading direction, text and background colour, logical label (Sec. 3, p. 1371) [s4]
- The format expresses reading order and "more complex relations between regions" (Sec. 3, p. 1371) [s4]
- Schema location cited: http://schema.primaresearch.org/PAGE/ (ref. [5], p. 1374) [s4]

## Open questions

- Curator check (L-000061, 2026-12-19): the 2006 reference was printed as "DAS, LNCS"; ref. [7] of [s1] says "7th IAPR International Workshop on Document Analysis Systems ... Springer", without "LNCS". Corrected to the reference as printed; the LNCS volume is for the scout of L-000032-4 (`paper/doi-10-1007-11669487-27`) to confirm. All other lines held against [s1]-[s4]. Card left `found`.
- Curator re-check (L-000410, 2026-12-19): every claim line checked again against s1-s4, including the corrected ref. [7] line; all hold. Set `verified`. Whether the 2006 workshop volume is an LNCS volume is still for `paper/doi-10-1007-11669487-27` to confirm.
