---
id: dataset/uw-i
type: dataset
title: UW English Document Image Database I (UW-I)
aliases: ["UW English Document Image Database I", "UW-I", "UW1"]
blocks: [B0, B1]
status: found
scope: in
sources:
  - url: https://www.haralick.org/conferences/71280952.pdf   # s1
    where: "paper/doi-10-1109-icdar-1995-602059 (Ha, Haralick & Phillips, ICDAR '95; a user of the dataset, not its source), copy of the publisher PDF on Haralick's site: Sec. 4 and ref. [9], p. 955. Read 2026-12-19."
  - url: https://lhncbc.nlm.nih.gov/LHC-publications/PDF/pub2001008.pdf   # s2
    where: "paper/doi-10-1109-34-910877 (Mao & Kanungo, IEEE TPAMI 23(3) 2001, pp. 242-256), IEEE-typeset PDF on the NLM LHNCBC site, sha256 f7616b58...f294. Printed page = PDF page + 241. Read 2026-12-19 (added by L-000091)."
links: [paper/doi-10-1109-icdar-1995-602059, dataset/uw-iii, paper/doi-10-1109-34-910877]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Stub card started from a paper that uses the dataset (scout, L-000036). Facts must come from the dataset's own source; a `read_paper` lead for ref. [9] is in `leads/inbox/L-000036-1.json` [s1]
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
