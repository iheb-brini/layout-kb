---
id: dataset/icdar2009-page-segmentation-competition
type: dataset
title: ICDAR2009 Page Segmentation Competition evaluation set
aliases: ["ICDAR2009 PSC dataset", "ICDAR 2009 page segmentation dataset"]
blocks: [B0, B1]
status: verified
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf   # s1
    where: "paper/doi-10-1109-icdar-2009-275, authors' copy: Sec. 1 p. 1370, Sec. 2-3 p. 1371, Fig. 1-2 p. 1371. Read 2026-12-19."
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2011_Clausner_PerformanceEvaluation.pdf   # s2
    where: "paper/doi-10-1109-icdar-2011-282, authors' copy: Sec. V p. 1407. Read 2026-12-19 (scout, L-000035)."
links: [paper/doi-10-1109-icdar-2009-275, dataset/prima-lad, concept/page-xml, metric/prima-measure, paper/doi-10-1109-icdar-2011-282]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from the competition report (scout, L-000037). The curator may decide to fold it into `dataset/prima-lad` as a subset [s1]

## What it is (≤5 lines)

- Evaluation set of the ICDAR2009 Page Segmentation Competition, selected from the expanded PRImA contemporary dataset (Sec. 1, p. 1370; Sec. 3, p. 1371) [s1]
- Contemporary documents with complex and simple layouts; emphasis on magazines and technical journals (Sec. 3, p. 1371; Sec. 7, p. 1374) [s1]
- A separate example dataset (images + ground truth) was given to participants before the evaluation images (Sec. 2, p. 1371) [s1]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Magazine pages and technical articles (complex and not) (Sec. 7, p. 1374) | [s1] |
| Pages (train/val/test) | Not stated in the competition report. The 2011 framework paper ran a scenario test on "23 contemporary documents also used in the ICDAR2009 Page Segmentation Competition" (scanned magazine and journal pages); it does not say these are the whole evaluation set (Sec. V, p. 1407) | [s2] |
| Classes (exact list) | text, graphics, line art, separator, noise (Sec. 3, p. 1371) | [s1] |
| Annotation format | PAGE XML; regions as isothetic polygons with metadata and reading order (Sec. 3, p. 1371) | [s1] |
| Licence | Not stated in the source (whole paper) | [s1] |
| Access | Not stated in the source; participants registered and downloaded (Sec. 2, p. 1371) | [s1] |
| Download URL(s) and size | Not stated in the source (whole paper) | [s1] |
| Official metric + eval script | PRImA measure (`metric/prima-measure`) and F-measure; no script location given (Sec. 4 p. 1371; Sec. 6 p. 1373) | [s1] |

## Known issues (label noise, overlaps, leakage)

- Results in Fig. 4 use region columns Image, Noise, Separator, Text, which differ from the five listed classes (Sec. 3 p. 1371; Fig. 4 p. 1374) [s1]
- Re-scoring this set with the 2011 framework gave "slightly different" absolute values from the 2009 scores (Sec. V, p. 1407) [s2]

## Local copy (dataset agent fills)

- Not downloaded (scout lead) [s1]

## Open questions

- Curator L-000209 (2026-12-19): the Pages row read s2 as "the PSC used 23 documents". s2 says only that its 23-document test set was also used in the PSC (Sec. V, p. 1407). The size of the 2009 evaluation set is not stated in s1 or s2; the row was reworded. All other claim lines hold against s1 (pp. 1370-1374, Fig. 4 read from the page image) and s2.
