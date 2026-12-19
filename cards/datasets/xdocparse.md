---
id: dataset/xdocparse
type: dataset
title: XDocParse
aliases: ["XDocParse benchmark"]
blocks: [B6]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2512.02498v4            # s1
    where: "Abstract, p. 1; Sec. 1 contribution list ('A New Large-Scale Multilingual Benchmark') and Figure 1, p. 2"
  - url: https://arxiv.org/abs/2512.02498v4            # s2
    where: "Sec. 4.3 Multilingual Evaluation on XDocParse, pp. 5-6; Table 2, p. 6"
  - url: https://arxiv.org/abs/2512.02498v4            # s3
    where: "Full text of v4 PDF, pp. 1-19, read in full on 2026-11-28: no statement of page count, document types, class list, annotation format, licence or download URL for XDocParse"
  - url: https://huggingface.co/dots-studio/dots.ocr    # s4
    where: "Model page README.md, 'Benchmark Results' section 2 'dots.ocr-bench': description line, end-to-end table, notes, 'Layout Detection' table; read 2026-11-28"
  - url: https://huggingface.co/api/datasets?search=XDocParse   # s5
    where: "Hugging Face dataset search for 'XDocParse': empty result list on 2026-11-28"
  - url: https://github.com/studio-dots-ai/dots.ocr     # s6
    where: "File tree at commit 36d7248 (no benchmark data files); README.md section 1.1 'Elo Score of different bench between latest models' (column 'XDocParse'); read 2026-11-28"
links:
  - paper/arxiv-2512.02498
  - method/dots-ocr
  - dataset/omnidocbench
  - dataset/dots-ocr-bench
  - metric/omnidocbench-overall-edit
  - metric/reading-order-edit-distance
  - metric/teds
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- An evaluation benchmark for end-to-end document parsing, introduced with dots.ocr in arXiv 2512.02498. [s1]
- Described as "a new, comprehensive evaluation suite constructed from real-world documents spanning 126 languages". [s2]
- Purpose stated by the authors: measure multilingual generalisation, because existing parsing benchmarks are mostly English and Chinese. [s2]
- Announced as "will release"; no public copy was located on 2026-11-28. [s1] [s5]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | "real-world documents spanning 126 languages"; document types not stated | [s2] |
| Pages (train/val/test) | Not stated in the paper; evaluation-only benchmark, no splits described | [s3] |
| Classes (exact list) | Not stated in the paper | [s3] |
| Annotation format | Not stated in the paper | [s3] |
| Licence | Not stated; no release found | [s3] |
| Access | Not available: the paper says "we introduce and will release XDocParse"; no download URL given | [s1] |
| Download URL(s) and size | None found: Hugging Face dataset search for "XDocParse" returned no result; the code repository holds no benchmark data files | [s5] [s6] |
| Official metric + eval script | Table 2 reports Overall Edit, Text Edit, Formula Edit, Table TEDS, Table Edit and Reading Order Edit; the paper names no evaluation script for XDocParse | [s2] |

- Systems evaluated in Table 2: MonkeyOCR-3B, doubao-1-5-thinking-vision-pro-250428, doubao-1-6, Gemini-2.5-Pro and dots.ocr. [s2]
- No layout detection score (mAP or F1) on XDocParse is reported in the paper. [s2]
- Figure 1 plots a "Multilingual" bar per model for XDocParse (82.3 for dots.ocr) without naming the scale; Table 2 gives Overall Edit 0.177 for dots.ocr. [s1] [s2]
- The code repository README at commit 36d7248 (2026-03-24) has a table with a column named "XDocParse" holding Elo scores for seven systems; it gives no size or download link for the benchmark. [s6]

## Possible alias: dots.ocr-bench (not confirmed)
- The official model page reports results on "dots.ocr-bench", described as "an inhouse benchmark which contain 1493 pdf images with 100 languages". [s4]
- The end-to-end table for dots.ocr-bench on the model page lists the same five systems with the same values as Table 2 of the paper (for dots.ocr: 0.177, 0.075, 0.297, 79.2, 0.186, 0.152). [s2] [s4]
- The language counts differ (126 in the paper, 100 on the model page), and neither source says the two names denote the same data. [s2] [s4]
- For dots.ocr-bench the model page states: "We use the same metric calculation pipeline of OmniDocBench" and "We delete the Page-header and Page-footer cells in the result markdown". [s4]
- The model page also gives a layout detection table on dots.ocr-bench with F1 for Overall, Text, Formula, Table and Picture at IoU=.50:.05:.95 and at IoU=.50. [s4]

## Known issues (label noise, overlaps, leakage)
- Size, document types, class list, annotation procedure and licence are undocumented in the paper, so reported scores cannot be checked or reproduced until the data are released. [s3]
- Identity with dots.ocr-bench is unresolved (see above). [s2] [s4]
- The benchmark was built by the authors of the best-scoring system in Table 2; how its pages were selected is not described. [s2]

## Local copy (dataset agent fills)
- None. No download source exists yet; the `download_dataset` lead is L-000368 (proposed by L-000018, accepted in L-000211). [s5]
