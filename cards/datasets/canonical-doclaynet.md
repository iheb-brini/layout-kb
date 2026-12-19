---
id: dataset/canonical-doclaynet
type: dataset
title: "canonical-DocLayNet"
aliases: ["canonical-DocLayNet", "DocLayNet canonical", "DocLayNet-canonical", "canonical DocLayNet"]
blocks: [B1, B2]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2509.11720v1            # s1
    where: "Section 'Data' (sections are unnumbered), text, p. 2: paragraphs starting 'DocLayNet (Pfitzmann et al. 2022) is a large-scale dataset' and 'To mitigate the negative impact'"
  - url: https://arxiv.org/abs/2509.11720v1            # s2
    where: "Section 'Data', first paragraph, pp. 1-2; Table 1 and caption, p. 2"
  - url: https://arxiv.org/abs/2509.11720v1            # s3
    where: "Section 'Evaluation Methods', p. 3; Table 3 (block 'DocLayNet canonical') and caption, p. 4; Section 'Results', text, p. 5"
  - url: https://huggingface.co/api/datasets?author=docling-project&limit=100   # s4
    where: "JSON list read 2026-11-28: 31 dataset ids; none contains 'canonical'. Re-read 2026-12-19 by curator L-000457: 35 ids, none contains 'canon'"
  - url: https://arxiv.org/html/2509.11720v1           # s5
    where: "whole text searched 2026-11-28 for a download link, a licence statement or a release statement for canonical-DocLayNet: none; the only URLs in the paper are github.com/docling-project/docling, huggingface.co/ds4sd/models, commoncrawl.org, github.com/docling-project/docling-eval and those in the reference list"
links: [paper/arxiv-2509.11720, dataset/doclaynet, method/docling-heron, metric/coco-map]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A reduced version of DocLayNet made for training and scoring detectors with 17 "canonical" layout classes; introduced in arXiv 2509.11720 ("We call this version of DocLayNet canonical-DocLayNet"). [s1]
- DocLayNet annotates only 11 of the 17 classes; pages that contain one of the six missing ("delta") classes are, per the authors, mislabeled or lack annotations for those elements. [s1]
- A helper detector (RT-DETRv2 trained on "a small, curated dataset" with all 17 classes) was run on "the full DocLayNet corpus"; pages it flagged as likely to contain a delta class were excluded. [s1]
- It is one of three evaluation sets of the Docling layout models (`method/docling-heron`) and part of their training corpus. [s3] [s2]

## Facts
| Field | Value | Source |
| --- | --- | --- |
| Domain / document types | Subset of DocLayNet pages; the paper describes DocLayNet as 80,863 unique pages in six document categories, multilingual | [s1] |
| Pages (train/val/test) | 22,101 / 2,804 / 1,574 ("training samples", "validation samples", "test samples") | [s1] |
| Classes (exact list) | Label space of the 17 canonical classes: Caption, Checkbox-Selected, Checkbox-Unselected, Code, Document Index, Footnote, Form, Formula, Key-Value Region, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text, Title | [s2] |
| Classes actually present | Retained pages "do not contain elements from the delta classes" (Document Index, Code, Checkbox-Selected, Checkbox-Unselected, Form, Key-Value Region), so by construction only the 11 DocLayNet classes occur | [s1] |
| Annotation format | Bounding boxes in COCO format; pages as PDF and as 150 dpi PNG (stated for the unified training corpus that contains this set) | [s2] |
| Filter | Helper detector confidence threshold 0.3, chosen after manual inspection among 0.3, 0.4 and 0.5 | [s1] |
| Licence | not stated in the paper | [s5] |
| Access | not stated in the paper; no public copy found (no dataset id containing "canonical" in the `docling-project` listing on the Hugging Face Hub) | [s5] [s4] |
| Download URL(s) and size | none found | [s4] |
| Official metric + eval script | The paper scores it with mAP-50:95 from "the COCO-Tools package (Blumenfeld et al. 2014)" on the test split, all predicted boxes, no post-processing; no script, version or commit is named (wording corrected by curator L-000457: the paper does name the package) | [s3] |

## Known issues (label noise, overlaps, leakage)
- The filter is an automatic detector; its precision and recall for the delta classes are not reported, so retained pages may still contain delta-class elements and clean pages may have been dropped. [s1]
- The paper says threshold 0.3 led to "the exclusion of 32%" of the samples, but the stated split sizes sum to 26,479 pages, which is 32.7% of DocLayNet's 80,863 pages (scout arithmetic on the paper's numbers); the paper does not explain the difference. [s1]
- Not stated: whether the train/val/test assignment of a page is the same as in the original DocLayNet, so leakage between the original DocLayNet test split and this set's train split cannot be ruled out from the paper. [s1]
- Not stated: whether box annotations of retained pages were changed in any other way ("post-processed version of the DocLayNet" is the only wording). [s2]
- Scores differ from the original DocLayNet: the authors report that "the canonical DocLayNet improves the mAP by 7.5% to 8.4% in comparison to the original DocLayNet" (COCO-tools, all boxes); in Table 3 the old-docling baseline differs by 0.036 (0.541 vs 0.505). [s3]

## Local copy (dataset agent fills)
- No local copy: no public download source was found on 2026-11-28, so no `download_dataset` lead was proposed. [s4]

## Curator notes
- Curator L-000457 (2026-12-19): every claim line checked against arXiv 2509.11720v1 (PDF; 'Data' p. 1-2, Table 1 p. 2, 'Evaluation Methods' p. 3, Table 3 p. 4, 'Results' p. 5, reference list p. 10) and the HF dataset list. All hold after the metric-row wording fix. Status set to verified. [s1] [s2] [s3] [s4] [s5]
