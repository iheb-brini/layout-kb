# Lecture: recovering layout structure (slide deck)

**Deck:** https://claude.ai/artifact/3XeUaXLqGqBtF49fDJ8G7C — claude.ai Slides artifact, 47 slides,
16:9, with speaker notes and click-by-click reveals; downloadable as PowerPoint or PDF from the
deck’s Share menu. Private to the owner until shared.
**Session:** DAR Pipeline B — Layout, Wednesday 2 December 2026, 75 minutes. Built 2026-11-29.

## Structure

The deck answers four questions: why layout analysis, when we need it, which problems it solves,
and one or more solutions per problem. An invoice, a two-column article, the 1906
*Call-Chronicle-Examiner* front page and St. Gallen Cod. Sang. 18 p. 116 are the running examples.

| Part | Minutes | Slides | Content |
| --- | --- | --- | --- |
| Intro | 0 | 1–2 | The question; the four questions; segmentation → layout → recognition |
| 1 · Why | 0–10 | 3–6 | The invoice: nine correct numbers, one right answer; five uses; where layout sits |
| 2 · When | 10–20 | 7–12 | When text alone is not enough; DocLayNet pages; article, newspaper, manuscript |
| 3 · Problems | 20–23 | 13 | Six problems: localization, classification, association, reading order, tables, new collections |
| P1 · Where? | 23–33 | 14–19 | Whitespace rule (profiles computed on our pages); detectors and segmenters; ARU-Net, Orli; few-page training |
| P2 · What? | 33–39 | 20–24 | PubLayNet labels; the red initial; DIVA-HisDB pixel classes; label sets, class heads, mapping |
| P3 · Together? | 39–50 | 25–33 | Newspaper articles; the A–D letter key linking glosses to passages; position rules, graph grouping, using the text |
| P4 · Next? | 50–58 | 34–38 | Five-line figure; scrambled transcript from real OCR; rules (our measurements), LayoutReader, pairwise sorting, joint models |
| P5 · Tables | 58–62 | 39–40 | Table parts as objects; consistent annotation; GloSAT (our runs) |
| P6 · New pages | 62–67 | 41–42 | DocLayNet detectors on historical pages (our runs); four fixes |
| Close | 67–75 | 43–47 | What each metric checks; recap table; handoff to recognition; credits; optional Arabic manuscript |

Each discussion prompt from the brief is on a slide in an orange “Ask the room” box; answers come in
on the next click. Speaker notes give the expected answers and the follow-up.

## Folder

| Path | Content |
| --- | --- |
| `project/deck.json`, `project/deck.css`, `project/slides/*.html` | The deck’s source, as published |
| `figures/` | Every image on the slides, as uploaded |
| `figures/src/build_figures.py` | Crops, close-ups, ink profiles and teaching annotations, from the downloaded sources |

## Images

Overlays are labelled on the slides as dataset ground truth, model output or teaching annotation.

| Image | Source | Licence |
| --- | --- | --- |
| Invoice | Rebuilt in HTML after a UK VAT invoice template (onlineinvoices.com); no image copied | — |
| Article page, its labels | Ohki & Shinogami 2014 in PubLayNet (`examples/PMC3976938_00002.jpg`, `samples.json`) | Page CC BY 3.0; labels CDLA-Permissive-1.0 |
| Reading-order numbers on it | Teaching annotation, column by column | — |
| DocLayNet pages | DocLayNet test split, boxes drawn (from `presentations/dla-domain-transfer`) | CDLA-Permissive-1.0 |
| 1906 front page, OCR | Library of Congress IIIF image and ALTO OCR, *The Call-Chronicle-Examiner*, 19 April 1906, p. 1 | Public domain |
| Article groups on it | Teaching annotation | — |
| Evening Star layout output | American Stories project page (Dell et al., arXiv 2308.12477) | CC BY 4.0 (paper) ⚑ |
| Cod. Sang. 18, p. 116 and details | e-codices IIIF (`csg-0018_116`), Stiftsbibliothek St. Gallen | CC BY-NC 4.0 ⚑ |
| Letter-key circles on it | Teaching annotation, read from the page | — |
| DIVA-HisDB p. 116 page and ground-truth overlay | Exported on the DGX from the dataset copy used by E-B7-04 (`figures/from-dgx/`, see its README) | CC BY 4.0; image e-codices |
| cBAD 2017 page | Zenodo 10.5281/zenodo.1491441, baselines drawn | CC BY-SA 4.0 |
| GloSAT page | Zenodo 10.5281/zenodo.5363457, cells drawn | BSD-3-Clause-Attribution |
| BL Or 11209, f. 32v | Qatar Digital Library | Public domain |
| Five-line figure | Quirós & Vidal 2022, Fig. 1 (Springer, open access) | CC BY 4.0 |
| ARU-Net, dhSegment | Redrawn for this project | — |
| Orli, LayoutReader, RT-DocLayout, PubTables-1M, Smock 2023, DocLayout-YOLO figures | Copied with their checked credits from `presentations/dla-domain-transfer/README.md` | CC BY 4.0 |
| Charts | Our DGX runs (E-B7-03, E-B7-04) | — |

⚑ **e-codices images are CC BY-NC 4.0:** fine for this non-commercial lecture with attribution;
replace them before any commercial use. ⚑ **American Stories:** the image was taken from the
project page; the licence recorded is the paper’s.

## Numbers on the slides

From papers: as printed, with the table named in each footer. From our runs (marked “our runs”):
`runs/2026112*` in this repository — E-B4-03 (reading-order rules), E-B5-03 (GloSAT tables),
E-B7-03 (DocLayNet detectors on HORAE-LSv2 and TextBite), E-B7-04 (DIVA-HisDB). Counts measured for
this lecture: 161 OCR text lines on the 1906 page; one blank gutter among the four column breaks.

## Open items

- The brief’s checklist items for you: agree terms with Monday’s segmentation lecture; rehearse
  against the timings above. The optional manuscript (slide 47) can be skipped.
- e-codices calls Cod. Sang. 18 a composite liturgical manuscript; the brief’s “St. Gall Psalter” refers
  to the psalm text on this page (Psalm 71, readable on the page).
