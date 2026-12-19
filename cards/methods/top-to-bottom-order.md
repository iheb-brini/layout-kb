---
id: method/top-to-bottom-order
type: method
title: "Top-to-bottom, left-to-right order (heuristic reading order)"
aliases: ["Heuristic Method", "left-to-right and top-to-bottom order", "naive (E-B4-03 rule)", "top-to-bottom rule"]
blocks: [B4]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2108.11591v2
    where: "s1: LayoutReader paper, arXiv PDF v2 (data/papers/arxiv-2108.11591.pdf, sha256 e2f934be...d971), read in full 2026-12-19: Sec. 1 p. 1 (OCR engines order tokens/lines top-to-bottom and left-to-right, citing Clausner et al. 2013; 'this heuristic is not optimal'); Table 1 and Sec. 3.4 p. 4; Sec. 5.1 p. 5 ('Heuristic Method: This method refers to sorting words from left to right and from top to bottom'); Table 2 and Sec. 5.4 p. 6; Sec. 5.6 and Tables 5-6 p. 7; Sec. 7 p. 8; reference list p. 9 (Clausner, Pletschacher, Antonacopoulos, ICDAR 2013, pp. 688-692)"
  - url: results/results.csv
    where: "s2: rows with method = method/top-to-bottom-order, read 2026-12-19: reported r-0630, r-0631 (Table 2), r-1434, r-1435 (Table 5), r-1440, r-1441 (Table 6), r-1932, r-1933, r-1934 (Table 1, merged by L-000415); reproduced r-0215, r-0216, r-0223, r-0224, r-0231, r-0232, r-0245, r-0246, r-0553, r-0554, r-0555, r-0680, r-0681, r-0682, r-0683"
  - url: experiments/E-B4-03/ro_rules.py
    where: "s3: repository file at commit 8e124180: docstring line 5 ('naive sort by (top y, left x)'), lines 16-17 (only bbox used; ties broken by input position), lines 36-42 (mirror() and naive())"
  - url: runs/20261217-experimenter-layoutreader-readingbank/notes.md
    where: "s4: lines 8 (heuristic = the ReadingBank src order), 12-25 (scorer validation, tokenisation), 31 and 37-39 (heuristic reproduced 0.6972 / 8.46 on whitespace words; 0.7667 / 9.99 on BERT tokens)"
  - url: runs/20261201-experimenter-reading-order-historical-layoutreader/notes.md
    where: "s5: line 5 (methods incl. naive and naive-rtl), lines 13, 22, 31 (naive scores on TextBite, OCR-D-LAYOUT-GT-DTA, AraMS-28k), line 38 (PaddleOCR-VL-matched comparison)"
  - url: runs/20261217-experimenter-rule-reading-order-omnidocbench/notes.md
    where: "s6: line 7 (E-B4-03 rules imported unchanged), line 35 (naive row), lines 69-70 (naive weak on OmniDocBench: 687 of 1,355 pages not single column)"
links: [paper/arxiv-2108.11591, method/layoutreader, method/xy-cut, dataset/readingbank, dataset/textbite, dataset/ocr-d-layout-gt-dta, dataset/arams-28k, dataset/omnidocbench-v1-5, metric/reading-order-bleu, metric/average-relative-distance, metric/kendall-tau, metric/reading-order-edit-distance]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A rule that puts the words (or lines, or regions) of a page in reading order by sorting them from top to bottom and from left to right. [s1]
- The LayoutReader paper uses it as its baseline, named "Heuristic Method": "sorting words from left to right and from top to bottom" (Sec. 5.1, p. 5). [s1]
- The paper says current OCR engines arrange recognised tokens or text lines "in a top-to-bottom and left-to-right way", citing Clausner et al. 2013, and that this heuristic is not optimal for multi-column templates, forms and invoices (Sec. 1, p. 1). [s1]
- The paper does not claim to introduce the rule; it is the paper that defines and scores it as a named baseline used by the reported rows in this repository (Sec. 1, p. 1; Sec. 5.1, p. 5). [s1][s2]

## Paradigm
- Rule-based; no training and no parameters (Sec. 5.1, p. 5; Table 2 lists no encoder for it, p. 6). [s1]

## Inputs / outputs
- Input: items with bounding boxes; in the paper, the words of a ReadingBank page; in Sec. 5.6, OCR text lines (Sec. 5.1, p. 5; Sec. 5.6, p. 7). [s1]
- Output: a permutation of the input items (a reading sequence). [s1]
- In ReadingBank the source side of every page is already in this order, so the heuristic prediction is the source order itself (Table 2 caption, p. 6). [s1][s4]

## Key idea (≤5 lines)
- Read the page as lines of text from the top, each from left to right; no column, table or form structure is used (Sec. 1, p. 1; Sec. 5.1, p. 5). [s1]
- The paper does not state the tie rule (how words count as being on the same line) or the coordinate used for sorting (Sec. 5.1, p. 5). [s1]
- Repository implementation `naive`: sort by (top y, left x), then by input position; only the box is used; a right-to-left variant mirrors x first (ro_rules.py lines 5, 16-17, 36-42). [s3]
- Because `naive` sorts on the exact top coordinate, it orders items primarily top to bottom; items on one visual line with different top edges are not grouped first (ro_rules.py line 42). [s3]

## Reported results
- ReadingBank test, word level, average page-level BLEU / ARD: 0.6972 / 8.46 (Table 2, p. 6); rows r-0630, r-0631. [s1][s2]
- ReadingBank adapted to Tesseract text lines, BLEU / ARD: 0.3391 / 13.61 (Table 5, p. 7); rows r-1434, r-1435. [s1][s2]
- ReadingBank adapted to commercial-OCR text lines, BLEU / ARD: 0.3752 / 10.17 (Table 6, p. 7); rows r-1440, r-1441. [s1][s2]
- Average sentence-level BLEU of this order against the ReadingBank ground truth, per split: train 0.6974, validation 0.6974, test 0.6972, all 0.6974 (Table 1, p. 4); train, validation and all are rows r-1932, r-1933, r-1934 (test = r-0630). [s1][s2]
- Paper conclusion: LayoutReader "significantly outperformed the left-to-right and top-to-bottom heuristics" (Sec. 7, p. 8). [s1]

## Reproduced results
- ReadingBank test, the src order scored as prediction: 0.6972 BLEU / 8.457 ARD on whitespace words (r-0680, r-0681), matching Table 2; 0.7667 / 9.988 on BERT-uncased tokens (r-0682, r-0683). [s2][s4]
- Run notes: Table 2 most likely scores this heuristic on whitespace words and the LayoutReader models on BERT tokens (notes lines 25, 37-38). [s4]
- `naive` on ground-truth regions or lines, E-B4-03: TextBite test Kendall tau 0.369 / edit distance 0.329 (r-0215, r-0216); OCR-D-LAYOUT-GT-DTA 0.8858 / 0.1395 (r-0223, r-0224); AraMS-28k 0.992 / 0.0012 (r-0231, r-0232). [s2][s5]
- Same rule on the GT regions matched by PaddleOCR-VL on OCR-D-LAYOUT-GT-DTA: 0.8758 / 0.1252 (r-0245, r-0246). [s2][s5]
- OmniDocBench v1.5 GT blocks, E-B4-01: Kendall tau 0.784 and edit distance 0.335 on content blocks (r-0553, r-0554); 0.284 under the toolkit text-block convention with oracle match (r-0555). [s2][s6]
- The reproduced historical and OmniDocBench rows apply the repository rule to regions, lines or blocks; they are not the paper's word-level setting. [s3][s5][s6]

## Code / weights
- No code is released for the heuristic in the paper; the repository's own implementation is `naive` in experiments/E-B4-03/ro_rules.py (standard library only). [s1][s3]
- No weights (no learning). [s1]

## Compute
- Not stated in the paper; the rule is a single sort over the page items (ro_rules.py line 42). [s1][s3]

## Open questions
- The earlier source the paper cites for this OCR-engine ordering, Clausner, Pletschacher and Antonacopoulos 2013 (ICDAR 2013, pp. 688-692), was not read in this lead; a `read_paper` lead for it is already queued as L-000264 (proposed as L-000151-3).
- Whether ReadingBank's src order groups words into lines before sorting left to right is not stated in the paper.
