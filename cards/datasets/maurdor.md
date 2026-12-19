---
id: dataset/maurdor
type: dataset
title: MAURDOR
aliases: ["MAURDOR campaign data", "Maurdor"]
blocks: [B1]
status: found
scope: in
sources:
  - url: https://hal.science/hal-01388088/document   # s1
    where: "paper/doi-10-1016-j-patcog-2016-10-023 (Eskenazi, Gomez-Krämer, Ogier, Pattern Recognition 64, 2017), HAL accepted manuscript: Sec. 7.2.1 p. 24 l. 610-619, footnotes 3-4 p. 24, Sec. 7.2.2 p. 24 l. 631-633, Sec. 6.1 pp. 20-21 l. 524-530. Printed manuscript pages. Read 2026-12-19. Secondary source."
links: [paper/doi-10-1016-j-patcog-2016-10-023, paper/doi-10-1145-3355610]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from a survey (secondary source, scout L-000094); the primary dataset paper is proposed as `leads/inbox/L-000094-6.json` and should replace these facts [s1]

## What it is (≤5 lines)

- Data of the MAURDOR evaluation campaign, led by the DGA, described as "the French equivalent of DARPA" (Sec. 7.2.1, p. 24, l. 610-612) [s1]
- Colour document images with complete ground truth: regions, region type, contained text, text type, text language, other metadata; ready-to-use evaluation tools (Sec. 7.2.1, p. 24, l. 615-618) [s1]
- Called the most comprehensive of the industry-led benchmarks and "the state of the art" among datasets by the survey (Sec. 7.2.1, p. 24, l. 615; Sec. 7.2.2, l. 632) [s1]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | All document types except comics, per the survey; no Asian or Cyrillic scripts, no historical documents | Sec. 7.2.1 p. 24 l. 618-619; Sec. 7.2.2 l. 632-633 [s1] |
| Pages (train/val/test) | "more than 8000" colour documents in total; splits not stated | Sec. 7.2.1 p. 24 l. 616 [s1] |
| Classes (exact list) | not stated; one cited work used 3 classes (graphics, typewritten, handwritten text) on 1000 MAURDOR documents | Sec. 6.1 pp. 20-21 l. 524-530 [s1] |
| Annotation format | not stated | [s1] |
| Licence | not stated | [s1] |
| Access | said to be publicly available, via the ELRA catalogue (footnote 4); terms not checked | Sec. 7.2.1 p. 24 l. 616; footnote 4 [s1] |
| Download URL(s) and size | catalog.elra.info/product_info.php?products_id=1242 (footnote 4); campaign site www.maurdor-campaign.org (footnote 3); size not stated; neither URL opened by this lead | footnotes 3-4, p. 24 [s1] |
| Official metric + eval script | evaluation tools included, names not given | Sec. 7.2.1 p. 24 l. 618 [s1] |

## Known issues (label noise, overlaps, leakage)

- Not reported by the survey; coverage gaps only: no Asian or Cyrillic scripts, no historical documents (Sec. 7.2.2, p. 24, l. 632-633) [s1]

## Local copy (dataset agent fills)

- None. Proposed as `leads/inbox/L-000094-7.json` [s1]
