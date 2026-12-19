---
id: concept/rlsa
type: concept
title: Run Length Smearing Algorithm (RLSA)
aliases: ["RLSA", "run-length smoothing", "run length smearing", "smearing"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20200628030006/https://dl.acm.org/doi/pdf/10.1145/3355610   # s1
    where: "paper/doi-10-1145-3355610 (BinMakhashen & Mahmoud 2019, ACM CSUR 52(6) Art. 109), publisher PDF via Wayback: Sec. 4.3.2 p. 109:18, ref [162] p. 109:36. Read 2026-12-19."
links: [paper/doi-10-1145-3355610, concept/layout-analysis-strategy]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a survey (secondary source). Seed lead L-000005 ("Document analysis system", Wong, Casey & Wahl 1982) and proposed lead L-000002-3 (Wahl, Wong & Casey 1982) should append the primary definition [s1]

## Definition

- Turns background pixels into foreground when the number of background pixels between two consecutive foreground pixels is below a threshold, i.e. it smears foreground pixels (Sec. 4.3.2, p. 109:18) [s1]
- The survey says RLSA was first introduced by Wahl et al. [162] for text-line analysis of simple layouts (Sec. 4.3.2, p. 109:18) [s1]
- Ref [162] as printed: Wahl, Wong, Casey, 1982, "Block segmentation and text extraction in mixed text/image documents", Computer Graphics and Image Processing 20(4), 375-390 (refs, p. 109:36) [s1]

## Why it matters for layout

- Called robust and simple, but thresholds need careful estimation (Sec. 4.3.2, p. 109:18) [s1]
- Sensitive to multi-sized or curvy text and to handwriting-style variation (Sec. 4.3.2, p. 109:18) [s1]

## Related methods / metrics

- Variants named: horizontal and vertical smearing in two directions (Shi & Govindaraju [147]); adaptive RLSA with two runs on connected components [109]; adaptive local connectivity map (ALCM) [156] (Sec. 4.3.2, p. 109:18) [s1]
- Used inside a hybrid pipeline with neural text/non-text detection and whitespace analysis [25] (Sec. 4.4, p. 109:19) [s1]

## Canonical sources

- Wahl, Wong & Casey 1982 (ref [162], p. 109:36) [s1]
