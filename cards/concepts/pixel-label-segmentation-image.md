---
id: concept/pixel-label-segmentation-image
type: concept
title: Pixel-label (colour-coded) page segmentation image
aliases: ["colour-based representation of segmentation", "pixel-accurate layout representation", "segmentation label image"]
blocks: [B0]
status: found
scope: in
sources:
  - url: https://www-live.dfki.de/fileadmin/user_upload/import/2027_icpr06PixAccRep_FsDkTmb.pdf   # s1
    where: "paper/doi-10-1109-icpr-2006-934 (Shafait, Keysers & Breuel, ICPR 2006, pp. 872-875), author PDF on the DFKI server, sha256 f3e2e7e5...c324; PDF p. N = proceedings p. 871+N. Read 2026-12-19."
links: [paper/doi-10-1109-icpr-2006-934, metric/pixel-correspondence-errors]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition

- A page segmentation into zones Z_1..Z_N stored as an image where each foreground pixel holds the index i of its zone (Sec. 2, pp. 1-2) [s1]
- Implemented as 24-bit RGB, allowing up to N = 2^24 − 1 labels; one colour (e.g. 0xffffff) is reserved for background (Sec. 2, p. 2) [s1]
- In ground truth, a unique colour (e.g. 0x000000) marks noise pixels (Sec. 3, p. 2) [s1]

## Why it matters for layout

- Independent of zone shape (not limited to rectangles or polygons) and storable in any lossless image format such as PNG (Abstract, p. 1; Sec. 2, p. 2) [s1]
- Proposed against DAFS and XML-based formats, which the authors say need specialised software to view (Sec. 1, p. 1) [s1]
- Lets background pixels be "don't care" in evaluation (Abstract, p. 1) [s1]

## Related methods / metrics

- `metric/pixel-correspondence-errors` is computed directly on two such images (Sec. 3, p. 2) [s1]
- The authors cite a similar representation for handwriting segmentation in Breuel's ref. [3] (Sec. 1, p. 1) [s1]

## Canonical sources

- Shafait, Keysers & Breuel, ICPR 2006, `paper/doi-10-1109-icpr-2006-934` (Sec. 2, pp. 1-2) [s1]
