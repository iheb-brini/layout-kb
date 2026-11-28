# A short history of document layout analysis

A slide deck on how document layout analysis (DLA) developed, from rule-based page
segmentation in the 1980s to the vision-language page parsers of 2025.

**Deck:** https://claude.ai/artifact/WjvRPFD4jx6qUgbJKR7Hry (claude.ai Slides artifact, 18 slides,
speaker notes included; downloadable as PowerPoint or PDF from the deck's Share menu).
The link is private until the owner shares it.

## Purpose and audience

- **Purpose:** give a short, checkable overview of the field's history for a talk or a reading group.
  It is separate from the knowledge-base pipeline: it writes no cards, leads or results.
- **Audience:** researchers and engineers with some computer-vision background who are new to DLA,
  and students. No prior knowledge of the older methods is assumed.
- **Length:** about 25–30 minutes.

## Sourcing

The deck follows the same rules as the knowledge base (`HANDOVER.md` §7): every date, name and
number on a slide comes from a primary source that was opened, with identifiers confirmed through
the arXiv API, Crossref, OpenAlex or Semantic Scholar. [sources.md](sources.md) lists one line per
claim with the URL and the page, section, table or figure. Numbers are reported by their authors and
were not reproduced. Nothing was taken from `legacy/`.

Two limits to know:
- Several 1980s–2000s papers are paywalled; for those only the Crossref record and the abstract were
  read, so the slides say no more than the title and abstract support.
- The X-Y cut's attribution to Nagy & Seth (1984) rests on DocBank's related-work section; the 1984
  paper's open copy was blocked by a bot check.

## Outline

Full slide-by-slide plan with speaker notes: [outline.md](outline.md).

| # | Slide | Section |
| --- | --- | --- |
| 1 | From cutting white gaps to reading the page | What layout analysis is |
| 2 | Two questions about every page (physical vs logical layout) | |
| 3 | Five overlapping stages | |
| 4 | Cut the page along its white gaps (RLSA, X-Y cut) | Rule-based, 1982–2009 |
| 5 | Grow regions from the characters up (Docstrum, area Voronoi) | |
| 6 | Model the white space, then the column grid (Breuel, tab-stops) | |
| 7 | Rules worked on the pages they were written for | |
| 8 | The ICDAR page segmentation competitions, 2003–2013 | Shared tests and ground truth |
| 9 | A shared dataset and a shared file format (PRImA, PAGE) | |
| 10 | For archives, evaluate baselines, not pixels (READ-BAD, cBAD) | |
| 11 | Label every pixel, then group the pixels (FCN, U-Net, dhSegment, ARU-Net) | Learned models and datasets |
| 12 | Treat each region as an object to detect (Mask R-CNN, YOLO, DocLayNet scores) | |
| 13 | Large datasets made training possible (PubLayNet, DocBank, DocLayNet) | |
| 14 | Pre-train on millions of pages, then fine-tune (LayoutLM v1–v3, DiT) | Pre-training and parsers |
| 15 | Layout becomes stage one of a page parser (MinerU, MinerU2.5, PaddleOCR-VL) | |
| 16 | Benchmarks now score the whole parse (OmniDocBench) | |
| 17 | What is still open (reading order, historical pages, robustness) | Open problems |
| 18 | The same three questions since 1982 | |

## Files

- `README.md`: this file.
- `outline.md`: slide-by-slide plan, on-slide text and speaker notes.
- `sources.md`: one line per factual claim, with its primary source and location.

To change the deck, edit it on claude.ai (or ask Claude to update the artifact above) and keep
`outline.md` and `sources.md` in step with it.
