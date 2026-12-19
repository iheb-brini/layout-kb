---
id: dataset/uw-i
type: dataset
title: UW English Document Image Database I (UW-I)
aliases: ["UW English Document Image Database I", "UW-I", "UW1"]
blocks: [B0, B1]
status: verified
scope: in
sources:
  - url: https://www.haralick.org/conferences/71280952.pdf   # s1
    where: "paper/doi-10-1109-icdar-1995-602059 (Ha, Haralick & Phillips, ICDAR '95; a user of the dataset, not its source), copy of the publisher PDF on Haralick's site: Sec. 4 and ref. [9], p. 955. Read 2026-12-19."
  - url: https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub2001008.pdf   # s2
    where: "paper/doi-10-1109-34-910877 (Mao & Kanungo, IEEE TPAMI 23(3) 2001, pp. 242-256), IEEE-typeset PDF on the NLM LHNCBC site, sha256 f7616b58...f294. Printed page = PDF page + 241. Read 2026-12-19 (added by L-000091)."
  - url: https://web.archive.org/web/20160408210141id_/http://haralick.org/conferences/geometric_logical.pdf   # s3
    where: "paper/doi-10-1109-cvpr-1994-323855 (Haralick, CVPR 1994, pp. 385-390), Wayback copy of the author scan, image only, sha256 7ff84c31...b0a5; locations are PDF pages 1-6 (no printed page numbers). Read 2026-12-19 (added by L-000101)."
  - url: https://www.haralick.org/book_chapters/guyon_97.pdf   # s4
    where: "paper/doi-10-1142-9789812830968-0030 (Guyon, Haralick, Hull & Phillips, Handbook of Character Recognition and Document Image Analysis, World Scientific 1997, Ch. 30, pp. 779-799), author-hosted scan, sha256 4f499985...2d75; printed page numbers. Read 2026-12-19 (added by L-000074)."
links: [paper/doi-10-1142-9789812830968-0030, dataset/uw-ii, paper/doi-10-1109-icdar-1995-602059, dataset/uw-iii, paper/doi-10-1109-34-910877, paper/doi-10-1109-cvpr-1994-323855]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Stub card started from a paper that uses the dataset (scout, L-000036). Facts must come from the dataset's own source; a `read_paper` lead for ref. [9] (inbox L-000036-1) was accepted at p3 by curator L-000209 [s1]
The aliases "UW-I" and "UW1" are this card's short names, not names printed in s1; s1 prints only "UW English Document Image Database I" (Sec. 4, p. 955) [s1]

## What it is (≤5 lines)

- A document image database developed at the University of Washington in 1993, intended for researchers in OCR and document image understanding, per Ha et al. 1995 (Sec. 4, p. 955) [s1]
- Ha et al. cite it as Phillips et al. 1993, ref. [9]: I.T. Phillips, S. Chen and R.M. Haralick, "English Document Database Standard," Proc. ICDAR, Japan, 1993 (References, p. 955) [s1]
- Relation to `dataset/uw-iii` is not stated in s1 (pp. 952-955) [s1]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Not stated in s1 beyond "English document images" | Sec. 4, p. 955 [s1] |
| Pages (train/val/test) | Not stated in s1; Ha et al. used "over 150" of its images, no split | Sec. 4, p. 955 [s1] |
| Classes (exact list) | Not stated in s1 | [s1] |
| Annotation format | Not stated in s1 | [s1] |
| Licence | Not checked | [s1] |
| Access | Not checked | [s1] |
| Download URL(s) and size | Not checked | [s1] |
| Official metric + eval script | Not checked | [s1] |

## Known issues (label noise, overlaps, leakage)

- None recorded yet [s1]

## Local copy (dataset agent fills)

- Not downloaded [s1]

## Note from paper/doi-10-1109-34-910877 (scout, L-000091, 2026-12-19)

- Mao & Kanungo 2001 state that 978 of the 1,601 UW-III pages correspond to University of Washington I data set pages, and use that subset (Sec. 8.1, p. 250) [s2]

## Note from paper/doi-10-1109-cvpr-1994-323855 (scout, L-000101, 2026-12-19)

- Haralick 1994 describes the data set of Phillips et al. (1993a,b) as having over 1000 English document images from scientific and technical articles, labelled with geometric layout and logical structure (Sec. 4, PDF p. 5) [s3]
- Its reference list is numbered, while the text cites author-year: [29] Phillips, Chen & Haralick 1993a, "CD-ROM Document Database Standard", 2nd ICDAR, Tsukuba, pp. 478-483; [30] Phillips, Ha, Haralick & Dori 1993b, "The Implementation Methodology for a CD-ROM English Document Database", 2nd ICDAR, pp. 484-487 (refs, PDF p. 6) [s3]
- The survey does not use the name "UW English Document Image Database I"; that this is the same database is not stated in s3 and is left to the curator (Sec. 4, PDF p. 5) [s3]

## Note from paper/doi-10-1142-9789812830968-0030 (scout, L-000074, 2026-12-19)

Source added: s4 = https://www.haralick.org/book_chapters/guyon_97.pdf (Guyon, Haralick, Hull & Phillips 1997, Handbook of Character Recognition and Document Image Analysis, Ch. 30, pp. 779-799; author-hosted scan, sha256 4f499985...2d75; printed pages) [s4]

- Guyon et al. name it "UW-I" and give 1147 pages of English technical journal articles (Sec. 4, p. 791) [s4]
- They cite UW-I and UW-II together as ref. [10]: Phillips, Ha, Haralick & Dori, "The implementation methodology for a CD-ROM English document database", ICDAR, Tsukuba, October 1993, pp. 484-487 (Sec. 4, p. 791; References, p. 799) [s4]
- UW-I also holds isolated degraded characters made with Baird's degradation model, OCR-accuracy scoring software and image degradation software (Sec. 4, p. 791) [s4]
- Estimated character substitution error rate of its text ground truth: about 60 per million characters (Sec. 4.4, p. 797) [s4]

## Open questions

- Curator L-000209 (2026-12-19): the scout numbered the two Haralick 1994 references [29] and [30]; the reference list of s3 is author-year and unnumbered, so the numbers were replaced by 1993a / 1993b.
- Curator L-000410 (2026-12-19): the L-000209 change above was wrong. The reference list of s3 is numbered ([1] to [37], PDF pp. 5-6); only the in-text citations are author-year. [29] and [30] are Phillips et al. 1993a and 1993b, as the scout wrote. The line now gives both. Every other claim line was checked again against s1-s4 and holds (s1 ref. [9] read from a page image, because the text layer garbles the reference numbers). Left `found` for one more check of the fixed line. All other claim lines were checked against s1-s4 and hold.
- Ha et al. cite "English Document Database Standard" (s1 ref. [9]); Haralick 1994 (s3) and Guyon et al. 1997 (s4) cite "CD-ROM Document Database Standard" by the same authors, ICDAR 1993, pp. 478-483. Whether these are one paper under two titles is for lead L-000036-1 to settle.
- Curator L-000458 (2026-12-19): re-check done. All four sources fetched again (s2-s4 sha256 prefixes match the ones recorded in `sources`; s1 has none recorded); s3 refs [29] and [30] and Sec. 4 'Reflections' read from 110 dpi renders of PDF pp. 5-6; s4 p. 791 = PDF p. 12, p. 797 = PDF p. 18, p. 799 = PDF p. 20. Every claim line holds; status set to `verified`. The title question in the line above stays open.
