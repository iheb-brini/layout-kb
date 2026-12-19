---
id: dataset/regim-official-complex-documents
type: dataset
title: "REGIM complex official documents set (1000 images, Benjelil et al. 2009)"
aliases: ["1000 official complex documents images data set", "Benjelil 2009 complex documents dataset"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20211025204748/http://www.cvc.uab.es/icdar2009/papers/3725a833.pdf   # s1
    where: "paper/doi-10-1109-icdar-2009-288 (Benjelil et al., ICDAR 2009), proceedings file via Wayback, sha256 7f04281b44ef5f3721d87dbc8c64da130f673a73dcb2f71ae51a498430d8583b: Abstract p. 833; Sec. 1 p. 833; Sec. 4-5 p. 836; Tables 2-4 pp. 836-837. Read 2026-12-19."
links: [paper/doi-10-1109-icdar-2009-288, method/regim-enis-page-segmentation, metric/correct-segmentation-rate]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Card exists because result rows from `paper/doi-10-1109-icdar-2009-288` need a dataset id; the paper gives no release or download for this set (pp. 833-837) [s1]

## What it is (≤5 lines)

- In-house evaluation set created by the authors: 1000 complex document images, 350 dispatch notes, 350 forms, 300 magazines (Sec. 5, p. 836) [s1]
- Described as official complex documents, multilingual and multi-script, possibly noisy, skewed and deformed, with tables, logos, stamps, handwriting and photos (Abstract p. 833; Sec. 1 p. 833) [s1]
- Example page in Fig. 5 contains Arabic text (Fig. 5a, p. 835) [s1]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | dispatch notes, forms, magazines; official multilingual multi-script documents | Sec. 5 p. 836; Abstract p. 833 [s1] |
| Pages (train/val/test) | 1000 total (350 / 350 / 300 by type); no split stated | Sec. 5, p. 836 [s1] |
| Classes (exact list) | text / non-text (Fig. 5f also shows noise) | Sec. 4 p. 836; Fig. 5f p. 835 [s1] |
| Annotation format | not stated; evaluation "based on expert report" | Sec. 5, p. 836 [s1] |
| Licence | not stated | pp. 833-837 [s1] |
| Access | no access route given | pp. 833-837 [s1] |
| Download URL(s) and size | none given | pp. 833-837 [s1] |
| Official metric + eval script | object-count R, P and CSR (`metric/correct-segmentation-rate`); no script | Sec. 5, p. 836 [s1] |

Separate KNN training material: 4664 text block and 1258 graphic block images, of which 600 + 600 used for training; their origin is not stated (Sec. 4, p. 836) [s1]

## Known issues (label noise, overlaps, leakage)

- Whether the KNN training blocks overlap the 1000 evaluation documents is not stated (Sec. 4-5, p. 836) [s1]

## Local copy (dataset agent fills)

- None: no public source is known; no `download_dataset` lead proposed (pp. 833-837) [s1]
