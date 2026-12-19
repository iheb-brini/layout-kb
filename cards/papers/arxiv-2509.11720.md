---
id: paper/arxiv-2509.11720
type: paper
title: "Advanced Layout Analysis Models for Docling"
aliases: ["Docling heron technical report", "Docling layout models technical report"]
blocks: [B2]
status: verified
scope: in
sources:
  - url: https://arxiv.org/abs/2509.11720v1            # s1
    where: "arXiv record (also https://export.arxiv.org/api/query?id_list=2509.11720): title, 19 authors, v1 published 2025-09-15 (only version on 2026-11-28), comment '11 pages. 4 figures. Technical report for the layout models of Docling', primary category cs.CV; PDF title page p. 1 (affiliation); HTML header (paper licence)"
  - url: https://arxiv.org/abs/2509.11720v1            # s2
    where: "Abstract, p. 1; Figure 1 and caption, p. 1"
  - url: https://arxiv.org/abs/2509.11720v1            # s3
    where: "Section 'Introduction' (sections are unnumbered), p. 1, incl. footnote 1"
  - url: https://arxiv.org/abs/2509.11720v1            # s4
    where: "Section 'Data', text, pp. 1-2"
  - url: https://arxiv.org/abs/2509.11720v1            # s5
    where: "Table 1 and caption, p. 2"
  - url: https://arxiv.org/abs/2509.11720v1            # s6
    where: "Section 'Object Detectors', text, pp. 2-3"
  - url: https://arxiv.org/abs/2509.11720v1            # s7
    where: "Table 2 and caption, p. 3"
  - url: https://arxiv.org/abs/2509.11720v1            # s8
    where: "Section 'Evaluation Methods', p. 3, incl. footnote 3"
  - url: https://arxiv.org/abs/2509.11720v1            # s9
    where: "Table 3 and caption, p. 4"
  - url: https://arxiv.org/abs/2509.11720v1            # s10
    where: "Section 'Results', text, pp. 3-5"
  - url: https://arxiv.org/abs/2509.11720v1            # s11
    where: "Table 4 and caption, p. 5"
  - url: https://arxiv.org/abs/2509.11720v1            # s12
    where: "Section 'Conclusion', p. 5"
  - url: https://arxiv.org/abs/2509.11720v1            # s13
    where: "Table 5 and caption, p. 9"
  - url: https://arxiv.org/abs/2509.11720v1            # s14
    where: "References, pp. 10-11 (entries 'Blumenfeld et al. 2014', 'Lv et al. 2024', 'Peng et al. 2024', 'Zhao et al. 2023', 'Weber et al. 2023', 'Livathinos et al. 2024')"
  - url: https://arxiv.org/html/2509.11720v1           # s15
    where: "whole text (HTML, and pdftotext of the PDF), searched 2026-11-28 for: 'held out', 'held-out', 'hold out', 'train split', 'training split', 'training set', 'leak', 'pycocotools', 'COCOeval', 'cocoapi', 'maxDets', '11 classes', 'input size', 'fine-tun', 'ImageNet', 'Objects365', 'Apache', 'seed' - 0 occurrences each"
  - url: https://huggingface.co/docling-project/docling-layout-heron   # s16
    where: "model card README.md at revision 8f39ad3c0b4c58e9c2d2c84a38465abf757272d8: YAML front matter 'license: apache-2.0'; first two paragraphs; section 'Inference code example'"
  - url: https://huggingface.co/api/models?author=docling-project&search=layout   # s17
    where: "JSON list read 2026-11-28: 7 repos (docling-layout-heron, -heron-101, -egret-medium, -egret-large, -egret-xlarge, -old, -heron-onnx), each with tag 'license:apache-2.0'"
  - url: https://api.github.com/repos/docling-project/docling   # s18
    where: "field license.spdx_id = 'MIT', html_url https://github.com/docling-project/docling, read 2026-11-28"
  - url: https://api.github.com/repos/docling-project/docling-eval   # s19
    where: "field license.spdx_id = 'MIT', html_url https://github.com/docling-project/docling-eval, pushed_at 2026-07-16, read 2026-11-28"
  - url: https://huggingface.co/api/datasets?author=docling-project&limit=100   # s20
    where: "JSON list read 2026-11-28: 31 dataset ids; none contains 'canonical' or 'v2' (DocLayNet entries are 'DocLayNet', 'DocLayNet-v1.1', 'DocLayNet-v1.2', 'icdar2023-doclaynet', 'doclaynet-pt-enriched-formula')"
links: [method/docling-heron, dataset/canonical-doclaynet, dataset/doclaynet, dataset/doclaynet-v2, dataset/wordscape, metric/coco-map, metric/coco-ap50, method/rt-detr, method/rtdetrv2, method/d-fine, code/docling-project-docling, code/docling-project-docling-eval]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## Summary (≤5 lines)
- Technical report from IBM Research (19 authors, arXiv v1 of 2025-09-15, 11 pages, paper licence CC BY 4.0) on the layout detectors of the Docling document-conversion pipeline. [s1]
- It presents five new models, heron and heron-101 (RT-DETRv2) and egret-m/-l/-x (D-FINE), next to the previous model old-docling (RT-DETRv1). [s7]
- The models are trained on a corpus of 150,000 single-page documents with 17 classes, built from a filtered DocLayNet, the proprietary DocLayNet-v2 and WordScape documents. [s4]
- They are scored on the test splits of DocLayNet (original), canonical-DocLayNet and DocLayNet-v2, with "COCO-tools" and with docling-eval, with and without a 0.5 score threshold and Docling post-processing. [s8]
- Authors' headline: heron-101 reaches mAP 0.780 on canonical-DocLayNet with 0.028 s/image on one Nvidia A100; on the original DocLayNet the best value is heron, mAP 0.699. [s12] [s10]

## Task(s) addressed
- B2 region detection: page-level object detection of layout elements, 17 classes, bounding boxes. [s4]
- B1 evaluation protocol (secondary): the same predictions are scored under three settings (all boxes, score > 0.5, Docling post-processing) and with two tools (COCO-tools, docling-eval). [s8]

## Method
- Model family card: `method/docling-heron` (covers heron, heron-101, egret-m, egret-l, egret-x and the baseline old-docling). [s7]
- Base detectors: RT-DETRv1 with ResNet-50 (`method/rt-detr`), RT-DETRv2 with ResNet-50 and ResNet-101 (`method/rtdetrv2`), D-FINE on HGNet-V2 in medium, large and xlarge sizes (`method/d-fine`). [s6]
- Only detectors released under permissive open-source licences were considered "because of legal constraints"; the YOLO family is excluded for that reason. [s6]
- Models were trained with the detectors' native code, then converted from pickle to safetensors with Hugging Face utilities; the final evaluations use the Hugging Face inference pipeline with the converted checkpoints. [s6]
- RT-DETRv2 models: 72 epochs, learning rate 1e-4, AdamW (betas 0.9, 0.999), weight decay 1e-4. [s6]
- D-FINE models: 132 / 80 / 80 epochs (medium / large / x-large), learning rates 2e-4 / 2.5e-4 / 2.5e-4, AdamW (betas 0.9, 0.999), weight decays 1e-4 / 1.25e-4 / 1.25e-4. [s6]
- Backbones (ResNet-50, ResNet-101, HGNet-V2) are "initialized with pre-trained weights"; the pre-training data is not named. [s6]
- Training augmentation: randomized distortions, zoom out, horizontal flips, and image resizing to 640x640. [s6]
- Docling post-processing (optional, also reads the original PDF): a per-label minimum score; each label is treated as "Picture", as a wrapping element ("such as a Form, Key Value Region, Table or Document Index") or as a regular element. [s8]
- Regular boxes are matched to the best overlapping PDF cells and adjusted to enclose exactly those cells; pictures covering more than 90% of a page are discarded; a regular element overlapping a "special" element becomes its child; in any group of overlapping elements only the best proposal is kept, chosen by rules on label, size and confidence. [s8]
- Not stated: training hardware, batch size, training time, training settings of old-docling. [s6]

## Datasets used
### Training data, and whether the DocLayNet test split was held out
- Training corpus: "a diverse dataset of 150'000 single-page documents, which include a total of 2.3M document layout elements", with 17 layout classes, COCO-format boxes, pages as PDF and as 150 dpi PNG. [s4]
- It "unifies a post-processed version of the DocLayNet document dataset together with the proprietary dataset DocLayNet-v2 and documents from the WordScape dataset". [s4]
- Table 1 gives element counts of the unified corpus per class and split: train 2,290,447, val 260,874, test 253,870, total 2,805,191 elements; it gives no page counts per split and no page counts per source dataset. [s5]
- Scout note: the text's "2.3M" elements equals the train column of Table 1 (2,290,447), not the total (2,805,191); the paper does not comment on this. [s5]
- DocLayNet part (`dataset/doclaynet` -> `dataset/canonical-doclaynet`): DocLayNet has 80,863 pages and only 11 of the 17 classes; the missing six ("Document Index", "Code", "Checkbox-Selected", "Checkbox-Unselected", "Form", "Key-Value Region") are called the "delta" classes. [s4]
- A filtering detector (RT-DETRv2 trained on "a small, curated dataset" with all 17 classes) was run on "the full DocLayNet corpus"; pages flagged as likely to contain a delta class at confidence threshold 0.3 were excluded. [s4]
- Thresholds 0.3, 0.4 and 0.5 were tried, "resulting in the exclusion of 32%, 25%, and 20% of the samples, respectively"; 0.3 was selected after manual inspection. [s4]
- The result, "canonical-DocLayNet", has 22,101 training, 2,804 validation and 1,574 test samples. [s4]
- Scout note (arithmetic on the paper's own numbers, not a statement of the authors): 22,101 + 2,804 + 1,574 = 26,479 pages, which is 32.7% of 80,863; this does not fit an "exclusion of 32%" and the paper does not explain the difference. [s4]
- DocLayNet-v2 (`dataset/doclaynet-v2`): "an improved, proprietary version of the original dataset", covers all 17 classes, test split of 7,613 single-page documents; train and validation sizes are not given. [s4]
- WordScape (`dataset/wordscape`): documents from the 2013 CommonCrawl snapshot; all WordScape documents containing any table annotation were removed because its "Table" label is often applied to full-page entities the authors class as "Form"; the number of WordScape pages used is not given. [s4]
- **Held-out status of the DocLayNet test split: not stated.** The paper never says that training used only the train split, nor that pages of the original DocLayNet test split were kept out of training; the words "held out", "train split", "training split", "training set" and "leak" do not occur. [s15]
- Not stated either: whether the canonical-DocLayNet train/val/test splits follow the original DocLayNet split assignment, so whether a page of the original DocLayNet test split can sit in the canonical-DocLayNet train split. [s4]
- What the paper does state is only that the corpus has train, validation and test splits (Table 1) and that evaluation uses "the respective test splits". [s5] [s8]
- Training data of the baseline old-docling: not stated. [s15]

### Evaluation data
- "The models were evaluated on the respective test splits of the DocLayNet (original and canonical) and the DocLayNet-v2 dataset." [s8]
- Runtime (Table 5) was measured on "the test split of DocLayNet". [s10]
- The number of pages in the original DocLayNet test split is not given in this paper; the canonical-DocLayNet test split has 1,574 samples and the DocLayNet-v2 test split 7,613. [s4]

## Reported results
### Split and evaluation tool behind the mAP numbers
- Split: test split of each dataset (see above). [s8]
- Tool for Table 3: "the COCO-Tools package (Blumenfeld et al. 2014)", described as computing AP and AR per class at IoU 0.50, 0.75 and 0.95, mAP averaged over IoU 0.50 to 0.95 in steps of 0.05, and AP for small, medium and large objects. [s8]
- The reference given for it, "Blumenfeld et al. 2014", is "CoCoTools: open-source software for building connectomes using the CoCoMac anatomical database" (Journal of Cognitive Neuroscience), which is not an object-detection scorer; the actual implementation and its version are therefore **not stated** ("pycocotools", "COCOeval", "cocoapi", "maxDets" do not occur). [s14] [s15]
- Three settings in Table 3: `direct-th0` = no post-processing, all predicted boxes; `direct-th50` = no post-processing, boxes with score above 0.5; `docling` = Docling post-processing, scores above 0.5 only. [s9]
- Tool for Table 4: docling-eval (https://github.com/docling-project/docling-eval): keep boxes with confidence above 0.50, set all remaining scores to 1.0, keep only labels present in both predictions and ground truth, skip every sample whose number of predicted boxes differs from the number of ground-truth boxes, then mAP over IoU 0.50 to 0.95 in steps of 0.05. [s8]
- Not stated: the input resolution at evaluation time (only the training resize 640x640 is given), and how predictions of the six delta classes are handled when scoring against the 11-class original DocLayNet ground truth. [s15]
- The authors say the class mismatch of the original DocLayNet "penalize[s] our metrics" and lowers AP for pages that contain delta classes. [s10]

### Result rows (merged as r-0043 to r-0054 in results/results.csv; # below = row order, r-0043 is #1)
- All twelve rows: values as printed (fraction 0-1), COCO-tools, test split of the named dataset, Table 3, p. 4. [s9]

| # | Model | Dataset | Setting | Metric | Value | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | heron | DocLayNet (original) | direct-th0 | mAP-50:95 | 0.699 | [s9] |
| 2 | heron | DocLayNet (original) | direct-th0 | AP-50 | 0.859 | [s9] |
| 3 | heron | DocLayNet (original) | direct-th50 | mAP-50:95 | 0.660 | [s9] |
| 4 | heron | DocLayNet (original) | docling | mAP-50:95 | 0.564 | [s9] |
| 5 | heron-101 | DocLayNet (original) | direct-th0 | mAP-50:95 | 0.696 | [s9] |
| 6 | heron | canonical-DocLayNet | direct-th0 | mAP-50:95 | 0.776 | [s9] |
| 7 | heron-101 | canonical-DocLayNet | direct-th0 | mAP-50:95 | 0.780 | [s9] |
| 8 | heron | DocLayNet-v2 | direct-th0 | mAP-50:95 | 0.751 | [s9] |
| 9 | heron-101 | DocLayNet-v2 | direct-th0 | mAP-50:95 | 0.758 | [s9] |
| 10 | egret-m | DocLayNet (original) | direct-th0 | mAP-50:95 | 0.686 | [s9] |
| 11 | egret-l | DocLayNet (original) | direct-th0 | mAP-50:95 | 0.672 | [s9] |
| 12 | egret-x | DocLayNet (original) | direct-th0 | mAP-50:95 | 0.671 | [s9] |

- Not extracted to result rows (this lead was capped at 12 rows): the remaining values of Table 3 (AP-75, AP-large/medium/small columns, the old-docling baseline, the other model/setting combinations), Table 4 (docling-eval mAP per model on DocLayNet and DocLayNet-v2) and Table 5 (runtime). [s9] [s11] [s13]
- The abstract's "78% mAP" for heron-101 is the canonical-DocLayNet value, per the Conclusion ("78% mAP score when measured on the canonical DocLayNet dataset"). [s12]
- The abstract's "20.6% - 23.9% mAP improvement over Docling's previous baseline" is not tied to a table in the text; the Conclusion ties 23.9% to heron-101 on canonical-DocLayNet. [s2] [s12]
- The paper has no per-class AP table. [s15]

## Code and weights
- Paper's statement: "All trained checkpoints, code, and documentation are released under a permissive license on HuggingFace"; URL given: https://huggingface.co/ds4sd/models. [s2] [s3]
- Weights found on the Hugging Face Hub under the organisation `docling-project`: `docling-layout-heron`, `docling-layout-heron-101`, `docling-layout-egret-medium`, `docling-layout-egret-large`, `docling-layout-egret-xlarge`, `docling-layout-old`, plus `docling-layout-heron-onnx`; each repo carries the tag `license:apache-2.0`. [s17]
- https://huggingface.co/docling-project/docling-layout-heron : licence `apache-2.0` (model card front matter); the card names this paper as the description of "model architecture, training datasets, and evaluation methodology" and adds no training-data or evaluation detail of its own. [s16]
- Docling pipeline (hosts the post-processing): https://github.com/docling-project/docling , licence MIT (GitHub licence field). [s18]
- docling-eval (tool behind Table 4): https://github.com/docling-project/docling-eval , licence MIT (GitHub licence field). [s19]
- Training code: none linked; the paper says only that the detectors' "native code implementations" were used. [s6]
- Training data release: none found; no dataset named canonical-DocLayNet or DocLayNet-v2 in the `docling-project` dataset listing on the Hub, and DocLayNet-v2 is called proprietary. [s20] [s4]

## Limitations stated by authors
- The paper has no limitations section; the points below are statements made in the text. [s15]
- Raw predictions without score filtering maximise mAP but are "very noisy with many overlapping bounding boxes"; filtered predictions look closer to the ground truth while scoring lower. [s10]
- "All variants of post-processing damage the mAP score by more than 10%", and removing low-score boxes lowers it to a lesser extent. [s10]
- Post-processing improves geometry, "but the assigned labels do not always match the ground truth" (example: a cluster labelled "Picture" where the annotation is "Table"). [s10]
- Original DocLayNet annotations mismatch the 17 canonical classes, which lowers AP on pages with delta classes. [s10]
- Document layouts yield ambiguous annotations; alternative layouts differing in geometry and class "may be acceptable" (Figure 4). [s10]
- "mAP may not always be a suitable metric to evaluate the layouts of documents." [s10]
- The docling-eval gap between DocLayNet and DocLayNet-v2 is attributed to DocLayNet-v2's higher layout complexity and to the docling-eval approach itself. [s10]
- The models are too small to saturate the A100; large batch sizes and 32 data-loading CPU threads were used for the GPU timings. [s10]

## Leads raised
- `leads/inbox/L-000017-1.json`: `check_code` `code/docling-project-docling`. [s18]
- `leads/inbox/L-000017-2.json`: `check_code` `code/docling-project-docling-eval`. [s19]
- `leads/inbox/L-000017-3.json`: `read_paper` `paper/arxiv-2408.09869` (Docling Technical Report, cited as Livathinos et al. 2024). [s14]
- `leads/inbox/L-000017-4.json`: `read_paper` `paper/arxiv-2407.17140` (RT-DETRv2). [s14]
- `leads/inbox/L-000017-5.json`: `read_paper` `paper/arxiv-2410.13842` (D-FINE). [s14]
- `leads/inbox/L-000017-6.json`: `read_paper` `paper/arxiv-2312.10188` (WordScape). [s14]
- Not proposed: RT-DETR (arXiv 2304.08069, cited as Zhao et al. 2023), because a proposal raised by lead L-000016 in `leads/inbox/` already targets `paper/arxiv-2304.08069`; DocLayNet, because seed lead L-000009 covers it. [s14]
