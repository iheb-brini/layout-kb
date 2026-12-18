---
id: dataset/uw-iii
type: dataset
title: UW3 database (UW-III)
aliases: ["UW3", "UW3 database", "UW-3"]
blocks: [B0, B1]
status: found
scope: in
sources:
  - url: https://static.aminer.org/pdf/PDF/000/140/219/two_geometric_algorithms_for_layout_analysis.pdf   # s1
    where: "paper/doi-10-1007-3-540-45869-7-23 (a user of the dataset, not its source), author preprint: Abstract p. 1, Sec. 4 pp. 10-11, Fig. 7 caption p. 9. Read 2026-12-19."
links: [paper/doi-10-1007-3-540-45869-7-23]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Stub card started from a paper that uses the dataset (scout, L-000034). s1 only calls it "the UW3 database"; the full name, owner and facts must be confirmed from the dataset's own source; a `read_paper` lead for it is in `leads/inbox/L-000034-4.json` [s1]

## What it is (≤5 lines)

- A document image database Breuel calls "the UW3 database", with page classes including "A" and "C" and ground truth that Breuel overlays on his output, judged in terms of zones (Sec. 4, p. 11) [s1]
- Breuel describes it as containing "such a diversity of documents that there were inherent ambiguities" for whitespace-shape rules (Sec. 4, p. 10) [s1]

## Facts

| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Not stated in s1 | [s1] |
| Pages (train/val/test) | No split stated in s1; the "A" and "C" classes together hold 221 pages, 73 multi-column, per Breuel | Sec. 4, p. 11 [s1] |
| Classes (exact list) | Not stated in s1 | [s1] |
| Annotation format | Not stated in s1; Breuel judges errors against ground-truth zones | Sec. 4, p. 11 [s1] |
| Licence | Not checked | [s1] |
| Access | Not checked | [s1] |
| Download URL(s) and size | Not checked | [s1] |
| Official metric + eval script | Not checked | [s1] |

## Known issues (label noise, overlaps, leakage)

- None recorded yet; Breuel's page count for the "A"+"C" subset is 221 in Sec. 4 and 223 in Sec. 5 of the same paper (Sec. 4, p. 11; Sec. 5, p. 12) [s1]

## Local copy (dataset agent fills)

- Not downloaded [s1]
