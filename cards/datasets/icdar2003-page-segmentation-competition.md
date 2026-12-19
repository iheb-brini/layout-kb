---
id: dataset/icdar2003-page-segmentation-competition
type: dataset
title: ICDAR2003 Page Segmentation Competition dataset
aliases: ["ICDAR2003 PSC dataset", "ICDAR 2003 page segmentation dataset"]
blocks: [B0, B1]
status: found
scope: in
sources:
  - url: https://www.primaresearch.org/www/assets/papers/ICDAR2003_Antonacopoulos_Competition.pdf   # s1
    where: "paper/doi-10-1109-icdar-2003-1227750, authors' copy: Sec. 2 p. 688, Sec. 3 pp. 689-690, Sec. 6 p. 691. Read 2026-12-19."
links: [paper/doi-10-1109-icdar-2003-1227750, metric/match-table-f-measure, dataset/prima-lad]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card started from the competition report (scout, L-000040). The report does not say how this dataset relates to `dataset/prima-lad`; the link is for the curator to check (Sec. 3, p. 689) [s1]

## What it is (≤5 lines)

- Dataset of scanned documents with region ground truth, created for the ICDAR2003 Page Segmentation Competition "and for later distribution" (Sec. 3, p. 689) [s1]
- Stated secondary objective: a dataset with additional images and ground truth for layout analysis researchers beyond ICDAR2003 (Sec. 2, p. 688) [s1]
- Participants got a training set (images + ground truth); the test set images were released one week before the closing date (Sec. 2, p. 688) [s1]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | General dataset: technical articles, memos, faxes, magazine pages, advertisements; test set: 25% technical articles (not necessarily Manhattan), 75% magazine pages | Sec. 3, p. 689 [s1] |
| Pages (train/val/test) | Test: 32 page images; training size not stated; no val split stated | Sec. 3, p. 689; Sec. 6, p. 691 [s1] |
| Classes (exact list) | text, graphics, line-art, separator, noise (simplified from the general dataset's types) | Sec. 3, pp. 689-690 [s1] |
| Annotation format | XML file per page, defined for the competition, regions as isothetic polygons; made with a semi-automated tool (ref. [4]) | Sec. 3, p. 689 [s1] |
| Licence | not stated | Sec. 2-3, pp. 688-689 [s1] |
| Access | not stated in the paper; participants registered to download | Sec. 2, p. 688 [s1] |
| Download URL(s) and size | not stated | Sec. 2-3, pp. 688-689 [s1] |
| Official metric + eval script | `metric/match-table-f-measure` (EDM per entity, SM overall); the evaluation system was not published | Sec. 2, p. 689; Sec. 4, p. 690 [s1] |

## Known issues (label noise, overlaps, leakage)

- Test images are binarised; the originals in the augmented dataset are colour (Sec. 3, p. 689) [s1]
- No label-noise or leakage analysis is reported (Sec. 3, p. 689) [s1]

## Local copy (dataset agent fills)

- Not downloaded (Sec. 2-3, pp. 688-689) [s1]
