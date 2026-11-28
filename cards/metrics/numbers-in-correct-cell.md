---
id: metric/numbers-in-correct-cell
type: metric
title: "% of Numbers in Correct Cell (TableVision reader benchmark 'Cells' score)"
aliases: ["Cells", "% of Numbers in Correct Cell", "figures filed in their own row and column", "cells correct"]
blocks: [B5]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s1: Table I and its note, p. 1"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s2: supplement 'The reader benchmark of Table I', paragraphs 'Readers and configurations' and 'Scores', p. 13"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s3: Tables S1 and S2 with their notes, p. 15; Table S4 with its note, p. 17; supplement 'Reference' and 'Protocol', p. 15"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s4: Sec. II 'Related work', p. 2; Sec. VI-A, p. 8"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s5: supplement 'The comb and the gate on words', p. 13-14; Sec. V-A Proposition 1, p. 6"
  - url: https://arxiv.org/pdf/2610.17448v1
    where: "s6: Sec. VI-F 'Readers against the same pages', p. 10-11"
links:
  - paper/arxiv-2610.17448
  - dataset/tablevision-reader-benchmark
  - method/tablevision
  - metric/county-columns-exact
  - metric/exact-total-released-columns
  - metric/teds
  - metric/grits
created_by: scout
updated: 2026-11-28
dead_reason: null
---

## Definition
- Name in Table I: "% of Numbers in Correct Cell", glossed as "read correctly and in their own row and column"; name in the supplement tables: "Cells". [s1] [s3]
- Exact text: "Cells counts the reference figures found in their own row and column as the reader files them, after reference rows are matched to output rows by the monotone alignment that shares the most figures and each panel is given the column offset that files the most figures." [s2]
- As text formula (this card's paraphrase of the sentence above): Cells = 100 x (number of reference figures whose value appears in the matched output row at the matched column position) / (number of reference figures), pooled over the panels of a page set; Table I gives 1214 numbers for the clean panels and 1494 for the hard pages. [s1] [s2] [s3]
- A "figure" is a printed number; the hard pages' 1494 figures are 1417 cells and 77 printed totals; a figure split at its thousands separator is rejoined before scoring. [s2] [s3]
- Rows and cells of the output: a text reader's rows are its own lines or its words grouped by vertical position, and the cells of a row are its integers from left to right; a table reader's rows and cells are its own, empty cells included. [s2]
- A figure must be both read correctly and placed correctly to count, so the score mixes recognition and structure; the same tables also report two position-free scores, "Characters" and "Figures". [s1] [s3]

## Sibling scores defined in the same protocol
- Characters ("% of Digits Correct"): reference digits reproduced under the one-to-one matching of reference figures to output figures, anywhere on the panel, that minimises the total edit distance; reading-order independent. [s2]
- Figures ("Figs."): reported as position-free in the table notes; no separate sentence defines it. [s3]
- In order: a figure counts if it is the k-th figure of its row in both the reference and the output, "which forgives every blank cell the reader lost". [s2]
- Rows: a row is exact if every figure is filed correctly and no figure stands in a blank cell. [s2]
- Cols ("County Columns 100% Correct", slug used in result rows: metric/county-columns-exact): a county column is exact if every cell and the printed total are filed correctly and no figure stands in a blank cell. [s1] [s2]
- Released (wrong) (slug used in result rows: metric/exact-total-released-columns): the number of columns whose filed cells sum exactly to the filed total, conditions (G1)-(G2) of the TableVision gate, with the number of those that are not exact in parentheses. [s3]

## How it is computed in the reference implementation
- The paper says its replication materials include the reader benchmark; no URL, file name or function name is given for the scorer. [s4]
- Alignment freedom given to every reader: monotone row alignment maximising shared figures, plus one column offset per panel maximising filed figures. [s2]
- Configuration choice: for each reader the configuration with the most cells filed, pooled over its panels, is the one reported; "none was chosen per panel". [s2]
- On the hard pages, which print no row labels, each county block is a panel and the reader's last line holding figures is taken as the total line for the Released count. [s3]

## Known pitfalls
- No bridge to TEDS or GriTS: the paper states that "TEDS, GriTS, and latency were not measured", and says of those benchmarks that they "score one page against a reference rendering of it". [s4]
- The best-configuration choice is made on the evaluation panels themselves, which the authors say "favors the reader". [s2]
- Numbers for Amazon Textract and the typists on clean pages come from four keyed pages, numbers for the open-source readers from seven panels; they are different page sets. [s3]
- Rows marked "TV" re-file a reader's words with a stand-in for the TableVision column comb fitted to the right edges of the words; they do not measure the pixel-based comb of the workflow. [s5]
- Blank cells: a text recognizer leaves no token for a blank cell (leader dots), so the figures after it slide one column left and are counted wrong; "In order" is the variant that forgives this. [s2] [s6]
- A sum-preserving displacement inside a column lowers this score but passes the exact-total check (typist A's column on Wisconsin 1940 p. 602 is the reported case), so "Released" and "Cells" can disagree. [s5] [s6]
- The unit scored is a printed number; the "Scores" paragraph defines no score for header text or row labels. [s2]

## Which datasets use it
- dataset/tablevision-reader-benchmark (clean panels, keyed pages, hard pages); no other use known. [s1] [s3]
