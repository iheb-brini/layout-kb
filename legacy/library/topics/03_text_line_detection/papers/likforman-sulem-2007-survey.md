---
type: paper
key: likforman-sulem-2007-survey
title: "Text Line Segmentation of Historical Documents: A Survey"
authors: [Likforman-Sulem, Zahour, Taconet]
year: 2007
venue: "International Journal on Document Analysis and Recognition"
doi: "10.1007/s10032-006-0030-6"
arxiv: ""
topics: [text_line]
introduces: []
uses_datasets: []
status: drafted
last_updated: 2026-05-12
---

# Likforman-Sulem, Zahour & Taconet (2007) — Text Line Segmentation Survey

## TL;DR
The foundational survey for classical text line segmentation, organising methods into five principal categories — projection-based, smearing, grouping, Hough transform, and stochastic — evaluated against the specific challenges of historical documents.

## What it is / what it does
This survey establishes the canonical taxonomy for pre-deep-learning text line segmentation methods. The five categories it identifies are: (1) projection profile methods, fast and simple but skew-sensitive; (2) smearing/RLSA-based methods, effective for printed text; (3) CC grouping methods including Docstrum; (4) Hough transform methods for detecting collinear component alignments; and (5) stochastic methods using HMMs or GMMs.

The survey evaluates each category against the specific challenges of historical documents: variable inter-line distances, non-uniform skew, touching components between adjacent lines, and degraded backgrounds. A key conclusion is that no single method is universally superior and that algorithm selection depends heavily on target collection characteristics.

A companion 2009 paper by the same group extended this to "Overlapping and multi-touching text-line segmentation by Block Covering analysis" for Arabic historical manuscripts.

## When to use it
- As the standard citation for classical text line segmentation taxonomy.
- When surveying the pre-2015 baseline landscape before introducing a deep learning method.
- For understanding which classical method to select for a given document type.

## When NOT to use it
- As a current state-of-the-art reference (2007; deep learning era begins ~2015).
- For guidance on curved baseline detection in complex handwritten manuscripts.

## How it connects
- Related: ogorman-1993-docstrum, kise-1998-voronoi, saabni-2011-seam-carving, asi-2014-astar (all surveyed or follow-up methods)
- Used by: diem-2017-cbad, diem-2019-cbad (cite this survey as baseline taxonomy)

## Notes
This is the primary survey citation for the classical text line segmentation literature. The IJDAR volume 9 (2007) also contains related methodology papers. The LTU project's classical methods documents (`docs/02_classical_methods/text_line_methods.md`) follow the taxonomy established here.

## Sources
- DOI: 10.1007/s10032-006-0030-6
- Originally extracted from: `docs/02_classical_methods/text_line_methods.md` §1, `docs/01_original_prompt/literature_study.md` §1.1
- Last checked: 2026-05-12
