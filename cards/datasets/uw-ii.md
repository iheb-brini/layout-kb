---
id: dataset/uw-ii
type: dataset
title: UW-II document image database
aliases: ["UW-II", "UW2"]
blocks: [B0, B1]
status: verified
scope: in
sources:
  - url: https://www.haralick.org/book_chapters/guyon_97.pdf   # s1
    where: "paper/doi-10-1142-9789812830968-0030 (Guyon, Haralick, Hull & Phillips, Handbook of Character Recognition and Document Image Analysis, World Scientific 1997, Ch. 30, pp. 779-799; written by the database's makers), author-hosted scan, sha256 4f4999859413ebd7e2bb22142b1a87b981c04b84e59d7155100a11da438e2d75; printed page numbers. Read 2026-12-19 (L-000074)."
links: [paper/doi-10-1142-9789812830968-0030, dataset/uw-i, dataset/uw-iii]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Stub card from a survey chapter by the database's makers, not from the dataset's own manual; the alias "UW2" is this card's short name, s1 prints "UW-II" (Sec. 4, p. 791) [s1]

## What it is (≤5 lines)

- Second University of Washington document image database, with English and Japanese technical journal pages and English memorandums, zoned and with line-by-line text ground truth (Sec. 4, p. 791) [s1]
- s1 says UW-III will add line drawings and word bounding boxes for each English page of UW-I and UW-II; see `dataset/uw-iii` (Sec. 4, p. 791) [s1]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | English technical journal articles 623 pages; Japanese technical journal articles 477 pages; English memorandums 62 pages | Sec. 4, p. 791 [s1] |
| Pages (train/val/test) | Counts as above; no split stated | Sec. 4, p. 791 [s1] |
| Classes (exact list) | Zone content and zone label value lists for the UW databases are printed in s1 Sec. 4.3.3; copied in `paper/doi-10-1142-9789812830968-0030` | Sec. 4.3.3, pp. 796-797 [s1] |
| Annotation format | Per-page files: page condition, page attribute, page bounding box, zone bounding box, zone attribute, text ground truth (zone-based, ASCII with escape sequences; Japanese in Unicode) | Sec. 4, pp. 791-792; Sec. 4.4, p. 797 [s1] |
| Licence | Not stated in s1 | [s1] |
| Access | "distributed on a CDROM media"; no terms stated | Sec. 4, p. 791 [s1] |
| Download URL(s) and size | Not stated in s1 | [s1] |
| Official metric + eval script | Not stated in s1; UW-II ships the "Illuminator" viewer from RAF, Inc. | Sec. 4, p. 791 [s1] |

## Known issues (label noise, overlaps, leakage)

- Estimated character substitution error rate of the text ground truth: about 40 per million characters (Sec. 4.4, p. 797) [s1]
- Zone boxes are hand-drawn, not the smallest bounding rectangle, and adjacent boxes may overlap (Sec. 4.3.1, p. 795) [s1]

## Local copy (dataset agent fills)

- Not downloaded [s1]
