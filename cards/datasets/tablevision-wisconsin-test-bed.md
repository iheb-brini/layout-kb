---
id: dataset/tablevision-wisconsin-test-bed
type: dataset
title: "TableVision Wisconsin Blue Book test bed (2201 verification columns)"
aliases: ["Wisconsin test bed", "2201-column test bed"]
blocks: [B5]
status: found
scope: unsure
sources:
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s1: Sec. VI-A 'Test bed, external evidence, and reproducibility', p. 8; Sec. VI-D, end of first paragraph, p. 10 (what the official-return check does not cover)"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s2: Sec. VI-B 'Gate outcomes on the test bed', p. 8; Table II, p. 9; Sec. III-D 'Release states', p. 4"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s3: Sec. I, p. 2; Sec. VI-G, p. 11; Sec. VII 'Limitations', p. 11-12"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s4: whole PDF text, 21 pages: every URL listed and searched for 'licence', 'license', 'Zenodo', 'Dataverse', 'OSF'; read 2026-11-28"
links:
  - paper/arxiv-2610.17448
  - method/tablevision
  - metric/exact-state-share
  - metric/accepted-sum-official-agreement
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## What it is (≤5 lines)
- The evaluation set of arXiv 2610.17448 for its exact-total gate: county-by-candidate "verification columns" (the precinct-level vote counts of one candidate in one county) transcribed from five Wisconsin Blue Book volumes. [s1]
- It is the output of the authors' own deployment ("the project's final per-volume data, withheld-column file, and repair log"), not an independent annotation. [s1]
- Scope is marked `unsure`: the released material is tabular records and column states; the paper names no page images, cell coordinates or structure annotations in it. [s3]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Printed election-return tables in the Wisconsin Blue Book, volumes 1925 (1924 gubernatorial primary), 1954, 1956, 1958, 1962 (general elections of 1952, 1954, 1956, 1960); eight contests | [s1] |
| Size | 71 counties per volume, 31 candidate or printed-category columns over the contests, 31 x 71 = 2201 verification columns | [s1] |
| Columns per volume | 1925: 497; 1954: 639; 1956: 213; 1958: 568; 1962: 284 | [s2] |
| Column length | From 8 rows (Florence County) to 375-693 rows (Milwaukee County); mean 44.7 rows over all volumes | [s1] [s2] |
| Released records | 2160 released columns, 91,216 long-format records | [s2] |
| Pages (train/val/test) | Number of pages not stated; no splits | [s1] |
| Classes (exact list) | Column states: EXACT, SOURCE DISCREPANCY, WITHHELD (UNVERIFIED does not occur in the test bed) | [s2] |
| Annotation format | Not stated ("long-format records") | [s2] |
| Licence | Not stated in the paper | [s4] |
| Access | No download location given in the paper; the precinct-level dataset "is the subject of a companion data descriptor", cited without identifier | [s3] [s4] |
| Download URL(s) and size | None given | [s4] |
| Official metric + eval script | Shares of columns per state; agreement of released sums with official county returns; replication scripts use a data snapshot of 27 Sep 2026 and are given without URL | [s1] [s2] |

## Known issues (label noise, overlaps, leakage)
- "none is an independent gold standard": the frozen inputs are the workflow's own outputs. [s1]
- External check data are official county returns taken from Wikipedia "Results by county" tables, for the two major candidates in seven of the eight contests only; the 1924 primary and minor candidates are not covered. [s1]
- The repair log describes the 118 flagged columns as staying withheld, while the final data release them with caution flags. [s1]
- The 1925 file retains two repeated place labels across seven candidates (14 excess rows). [s3]
- "the audited release holds no row-level inventory of first-pass readings and read totals"; model versions, prompts, raw independent reads and full image-coordinate traces are incomplete or absent. [s3]

## Local copy (dataset agent fills)
- Not downloaded; no public location known on 2026-11-28 and no `download_dataset` lead proposed for it (see the open question in paper/arxiv-2610.17448). [s4]
