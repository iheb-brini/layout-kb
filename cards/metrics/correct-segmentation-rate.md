---
id: metric/correct-segmentation-rate
type: metric
title: "Correct Segmentation Rate (CSR), Benjelil et al. 2009"
aliases: ["CSR", "correct segmentation rate", "correct classification rate"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://web.archive.org/web/20211025204748/http://www.cvc.uab.es/icdar2009/papers/3725a833.pdf   # s1
    where: "paper/doi-10-1109-icdar-2009-288 (Benjelil et al., ICDAR 2009), proceedings file via Wayback, sha256 7f04281b44ef5f3721d87dbc8c64da130f673a73dcb2f71ae51a498430d8583b: Sec. 5 formulas p. 836; Tables 1-4 pp. 836-837. Read 2026-12-19."
links: [paper/doi-10-1109-icdar-2009-288, metric/precision, metric/recall, metric/f-measure, dataset/regim-official-complex-documents, method/regim-enis-page-segmentation]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- Object-count evaluation "based on expert report" (Sec. 5, p. 836) [s1]
- R = cdo / eo; P = cdo / do; CSR = (p.r) / (p + r), as printed (Sec. 5, p. 836) [s1]
- cdo: number of correctly detected objects; eo: estimated number of objects; do: number of detected objects (Sec. 5, p. 836) [s1]

## Reference implementation

- None: no code is published; how an object counts as "correctly detected" (overlap rule, label check) is not stated (pp. 833-837) [s1]

## Known pitfalls

- The printed formula (p.r)/(p+r) is half the usual harmonic mean 2pr/(p+r), yet the reported CSR values are on the same scale as R and P (e.g. R 94.83%, P 92.33%, CSR 93.44%) (Sec. 5 and Table 1, p. 836) [s1]
- The Table 1 caption says "Correct classification rates" while Tables 2-3 say "Correct segmentation rates"; Table 4 gives no metric name (Tables 1-4, pp. 836-837) [s1]

## Datasets that use it

- `dataset/regim-official-complex-documents` (Tables 1-4, pp. 836-837) [s1]
