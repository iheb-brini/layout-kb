---
type: paper
key: lomov-2025-yolo-htr
title: "YOLO-HTR: Page-Level Recognition of Historical Handwritten Document Collections"
authors: [Lomov, Stepochkin, Kropotov]
year: 2025
venue: AIST
doi: "10.1007/978-3-031-88036-0_12"
arxiv: ""
topics: [htr_ocr, text_line]
introduces: []
uses_datasets: []
status: stub
last_updated: 2026-10-15
---

# YOLO-HTR (AIST)

## TL;DR
Page-level HTR that couples a YOLOv8 detection head with a Vertical-Attention-Network-style decoder, avoiding explicit line cropping, for Russian historical archive collections.

## Sources
- DOI: 10.1007/978-3-031-88036-0_12 (AIST 2023 proceedings, LNCS, pp. 208–220, published 2025)
- Authors confirmed via Crossref 2026-10-15.
- Architecture details (YOLOv8 + VAN decoder, modified CTC) carried from Gemini report; not re-checked.
- Originally extracted from: `library/topics/03_text_line_detection/surveys/recent-2024-2025.md` (Gemini deep-research reports)
