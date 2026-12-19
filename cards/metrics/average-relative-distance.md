---
id: metric/average-relative-distance
type: metric
title: Average Relative Distance (ARD)
aliases: ["ARD", "Average Relative Distance"]
blocks: [B4]
status: found
scope: in
sources:
  - url: https://arxiv.org/abs/2108.11591v2
    where: "s1: arXiv PDF v2, Sec. 5.3 'Evaluation Metrics' (ARD definition and formula), p. 6; Sec. 5.4 discussion of omissions, p. 6; Tables 2-6, p. 6-7"
  - url: runs/20261217-experimenter-layoutreader-readingbank/notes.md
    where: "s2: section 'Scorer validation' (table of heuristic ARD variants on ReadingBank test, 50,009 pages; paper value 8.46)"
  - url: results/results.csv
    where: "s3: rows with metric = metric/average-relative-distance (31 rows on 2026-12-19: r-0631, r-0633 to r-0679 odd ids, r-0681 to r-0691 odd ids)"
  - url: results/inbox/L-000151.csv
    where: "s4: six rows with metric = metric/average-relative-distance from Tables 5-6 (text-line order), not yet merged on 2026-12-19"
links: [paper/arxiv-2108.11591, method/layoutreader, dataset/readingbank, metric/reading-order-bleu, method/top-to-bottom-order]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Definition
- ARD measures the relative distance between the common elements of two orderings; it allows omitted elements in the generated sequence but penalises them (Sec. 5.3, p. 6). [s1]
- Given A = [e_1, ..., e_n] (reference) and B = [e_i1, ..., e_im] (generated, {i1..im} a subset of {1..n}): s(e_k, B) = |k - I(e_k, B)| if e_k is in B, else n; ARD(A, B) = (1/n) * sum over e_k in A of s(e_k, B), with I(e_k, B) the index of e_k in B (Sec. 5.3, p. 6). [s1]
- Lower is better; the unit is positions (Table 2 header "ARD ↓", p. 6). [s1]

## Reference implementation
- The paper gives the formula only; it names no scoring script for ARD (Sec. 5.3, p. 6). [s1]
- Our run found that only one reading reproduces the paper's heuristic ARD of 8.46: elements are word strings and the j-th occurrence of a word in A is matched to its j-th occurrence in B (8.457); permutation distance on word positions gives 9.682, and matching to the first occurrence gives 35.442. [s2]

## Known pitfalls
- An omitted element costs n, so models that drop tokens get a large ARD even when the order of the kept tokens is right; the paper gives this as the reason the text-only variants have higher ARD than the heuristic (Sec. 5.4, p. 6). [s1]
- The paper does not say how repeated words are matched or which tokenisation is used; values change with both (table of variants). [s2]

## Datasets that use it
- `dataset/readingbank`, word level (Tables 2-4, p. 6-7) and on a text-line adaptation (Tables 5-6, p. 7). [s1]

## Primary source (L-000160, 2026-12-19)
- ARD is introduced in the LayoutReader paper, `paper/arxiv-2108.11591`: "The ARD score is proposed to evaluate the difference between reordered sequences", with no citation to earlier work (Sec. 5.3, p. 6). [s1]
- Definition re-checked word by word against the arXiv v2 PDF (Sec. 5.3, p. 6); the formula above matches. [s1]

## Reported results
- Table 2, word level, left-to-right, top-to-bottom inputs: r-0631 (heuristic, 8.46), r-0633, r-0635, r-0637, r-0639 (LayoutReader variants). [s3]
- Table 3, input-order study on ordered test inputs, r = 100% and 50%: r-0641 to r-0655, odd ids (8 rows). [s3]
- Table 4, input-order study on shuffled test inputs, r = 100%, 50%, 0%: r-0657 to r-0679, odd ids (12 rows). [s3]
- Tables 5-6, text-line order with Tesseract and a commercial OCR: six rows pending in the L-000151 inbox, no result id yet. [s4]

## Reproduced results
- r-0681, r-0683: heuristic (ReadingBank src order), whitespace and BERT tokenisation, run 20261217-experimenter-layoutreader-readingbank. [s3]
- r-0685, r-0687: released LayoutReader (text + layout) weights, whitespace and BERT tokenisation, same run. [s3]
- r-0689, r-0691: third-party layout-only port hantian/layoutreader, not the paper's model, same run. [s3]
