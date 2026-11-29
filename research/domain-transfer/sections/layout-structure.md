# Layout structure: single, multi-column, non-Manhattan, dense pages, tables and reading order

Axis: what happens to layout analysis, reading order and table recognition when the page structure changes, and what helps. Researched 2026-11-29. Every claim carries a tag that points to the reference list at the end. All gaps are computed by this section from numbers printed in one paper, with one model and one metric; the computation is given in the table.

## Summary (5 lines)

1. Page structure is a domain shift of its own: on OmniDocBench, every listed parser and VLM has a worse reading-order edit distance on "complex" pages than on single-column pages (for example Qwen2-VL-72B 0.066 against 0.394) [Ouyang 2025, Table 5].
2. Detectors trained on one structural family drop sharply on another: a Mask R-CNN trained on PubLayNet scores 93 mAP on PubLayNet but 30 on DocLayNet, while a DocLayNet-trained one loses less (78 to 59) [Pfitzmann 2022, Table 5]; free-style "Reports" and "Others" pages are the hardest in the ICDAR 2023 DocLayNet competition [Auer 2023, Table 1].
3. Reading-order models trained on Word-born pages (ReadingBank) degrade with column count: LayoutReader falls from 0.988 BLEU-4 on single-column to 0.595 on three-column OmniDocBench pages, below plain XY-cut (0.702) [Liu 2025, Table 5].
4. Historical newspapers combine density, many columns and old typefaces: a model trained on one German newspaper keeps paragraph F1 (0.95 to 0.90) on unseen titles but loses tables (0.90 to 0.67) and headers (0.80 to 0.40) [Schultze 2025, Tables 4 and 10].
5. For tables, the cross-domain loss is mostly in exact structure, not in cell-level similarity: TATR trained on FinTabNet reaches 0.787 exact match in-domain but 0.417 on ICDAR-2013, and aligning plus combining datasets lifts ICDAR-2013 to 0.810 [Smock 2023, Tables 4 and 5].

## Findings

### 1. Classical rule-based methods and the Manhattan assumption

- Shafait, Keysers and Breuel evaluated six classical page-segmentation algorithms (x-y cut, smearing, whitespace analysis, constrained text-line finding, Docstrum and Voronoi) on UW-III, and state that their error-type score identifies "several specific flaws" in individual methods [Shafait 2008, abstract]. The full text is not open; the abstract gives no per-algorithm numbers, so none are reported here.
- The PRImA layout dataset was built with an explicit emphasis on "both complex and simple layouts" of contemporary documents, including colour originals, because earlier datasets did not represent complex layouts [Antonacopoulos 2009, abstract]. Full text not open; abstract only.
- In the ICDAR 2017 competition on documents with complex layouts (RDCL2017), seven methods were compared (five submitted, one commercial, one open-source system); the organisers conclude that there is "still a considerable need" for methods robust to layout challenges, especially non-textual content [Clausner 2017, abstract]. Full text not open; abstract only.
- On OmniDocBench reading order, plain XY-cut reaches 0.895 BLEU-4 on single-column pages but 0.695 on double-column, 0.702 on three-column and 0.717 on complex pages [Liu 2025, Table 5]. The authors of XY-Cut++ state that existing methods "struggle with complex layouts (e.g., multi-column newspapers)" [Liu 2025, abstract].
- What helps for rule-based ordering: XY-Cut++ (pre-masking of spanning elements, multi-granularity segmentation, cross-modal matching) raises BLEU-4 to 0.993 / 0.951 / 0.967 / 0.901 on single / double / three-column / complex OmniDocBench pages [Liu 2025, Table 5], and to 0.986 on its complex DocBench-100 subset against 0.749 for XY-cut [Liu 2025, Table 4]. The paper does not say whether these tables use ground-truth or detected blocks; it describes both protocols but does not tie either to a table [Liu 2025, Sec. 3.2, 3.4, 5.1].

### 2. Learned detectors across layout families

- DocLayNet cross-dataset test (Mask R-CNN R50, mAP@0.5:0.95 on common labels): trained on PubLayNet, 93 on PubLayNet, 34 on DocBank, 30 on DocLayNet; trained on DocLayNet, 59 on PubLayNet, 47 on DocBank, 78 on DocLayNet [Pfitzmann 2022, Table 5]. For the PubLayNet-trained model, Table mAP falls from 95 to 49 and Figure from 96 to 23 on DocLayNet [Pfitzmann 2022, Table 5]. The authors note that label sets and list clustering differ between datasets, so Text mAP is depressed by annotation style, not only by layout [Pfitzmann 2022, Sec. 5 "Dataset Comparison"].
- DocLayNet's own split is by document; a page-wise random split raises mAP from 72 to 84 (11 classes) and from 78 to 87 (5 classes), which the authors attribute to documents having "a unique styling" [Pfitzmann 2022, Table 4 and Sec. 5]. Layout style therefore leaks between pages of one document, and page-wise splits overstate generalisation.
- The DocLayNet paper describes its six categories (Financial Reports, Manuals, Scientific Articles, Laws & Regulations, Patents, Government Tenders) and says Financial Reports and Manuals carry "a large amount of free-style layouts" [Pfitzmann 2022, Sec. 3]; it does not print mAP per document category (checked in the arXiv v1 text).
- Per-category numbers exist for the ICDAR 2023 competition test set (498 new pages, scored per category and averaged equally): the organisers' YOLOv5-m baseline trained only on DocLayNet scores 0.70 on Patents, 0.52 on Manuals, 0.38 on Reports and 0.35 on the new "Others" category; the winning team (docdog) scores 0.84 / 0.69 / 0.66 / 0.62 [Auer 2023, Table 1]. The paper names the "diverse, free-style layouts" of Reports and Others as the bigger challenge and Patents as the most uniform [Auer 2023, Sec. on results].
- On OmniDocBench's layout subset, mAP varies far more by page type than by model: DiT-L scores 66.13 on academic literature but 23.65 on newspapers, 3.40 on exam papers and 0.21 on notes; DocLayout-YOLO (v10m) scores 64.64 / 57.54 / 35.40 / 9.54 on the same types [Ouyang 2025, Table 6]. The paper does not state each detector's training data in that table, so part of the spread is label-set mismatch, not structure alone.
- PubLayNet's authors state that models trained on it "accurately recognize the layout of scientific articles" [Zhong 2019, abstract]; the cross-dataset numbers above show that this does not extend to free-style corporate pages [Pfitzmann 2022, Table 5].

### 3. VLM and pipeline parsers on multi-column, magazine and newspaper pages

- OmniDocBench reading order (normalised edit distance, lower is better; mean over pages): Qwen2-VL-72B 0.066 single, 0.145 double, 0.204 three-column, 0.394 complex; InternVL2-76B 0.082 / 0.312 / 0.682 / 0.444; GPT-4o 0.109 / 0.204 / 0.254 / 0.426; MinerU 0.311 / 0.101 / 0.117 / 0.385 [Ouyang 2025, Table 5]. The subset sizes are 477 single, 126 double, 45 three-column and 213 complex pages (120 more are "one & more mixed") [Ouyang 2025, Table S3]. The paper reports that MinerU wrongly merges columns on complex layouts [Ouyang 2025, discussion of Table 5; section not recorded].
- OmniDocBench text edit distance by page type: newspapers are the worst or near-worst type for every general VLM (Qwen2-VL-72B 0.676 against 0.085 on academic papers; InternVL2-76B 0.903; GPT-4o 0.751), while the pipeline MinerU scores 0.171 on newspapers [Ouyang 2025, Table 3]. Magazines sit between (Qwen2-VL-72B 0.071, MinerU 0.072) [Ouyang 2025, Table 3]. The newspaper subset has 111 pages and the magazine subset 97 [Ouyang 2025, Table S3].
- These numbers are from the OmniDocBench v2 arXiv version (March 2025) with the model versions of that time; this section found no per-column breakdown for newer parsers (see open questions).

### 4. Historical newspapers against book and modern pages

- Chronicling Germany: 801 pages (1617–1933), up to 500 elements per page, 651 train / 50 val / 80 in-distribution test / 20 out-of-distribution test pages; the OoD pages come from five newspapers absent from training (1813–1930) [Schultze 2025, Tables 1 and 3, Sec. 3]. The authors attribute difficulty to dense layouts and the Fraktur typeface, which differs from the Antiqua fonts of most training data [Schultze 2025, section not recorded].
- Their dhSegment-style U-Net (ResNet-50 encoder, trained only on in-distribution pages) gets pixel F1 0.95 (paragraph), 0.90 (table), 0.80 (header), 0.69 (heading) in-distribution, and 0.90 / 0.67 / 0.40 / 0.50 on OoD newspapers [Schultze 2025, Table 4 col. "iD only" and Table 10]. Vertical and horizontal separators drop from 0.72 / 0.73 to 0.58 / 0.57 [same tables].
- The American Stories pipeline (YOLOv8, trained on US newspapers) applied zero-shot to Chronicling Germany gets table F1 0.45 in-distribution and 0.16 OoD, and header F1 0.26 and 0.07 [Schultze 2025, Tables 4 and 10, column "Dell et al."]; the authors could not fine-tune it [Schultze 2025, Sec. 4.1].
- American Stories itself reports layout mAP@50:95 of 63.48 overall, 88.64 headlines and 91.31 articles on ten hand-labelled full-page scans, and rule-based headline–article association F1 of 97.0 on 214 pairs [Dell 2023, Table 2]. Articles spanning several boxes (about 3.8%) or pages (0.2%) are not linked in that release [Dell 2023, Sec. on article association]. Ten pages is a small evaluation set.
- Newspaper Navigator (Faster R-CNN R50-FPN, trained on WWI-era Beyond Words annotations) reports one-class AP of 75.1% on its validation set, 48.1% on 500 pages from 1875–1900 and 12.1% on 500 pages from 1850–1875; headlines fall to 51.6% and 21.2% [Lee 2020, Tables 2 and 4, Sec. 9.1]. Table 4 does not restate the IoU range of Table 2 [Lee 2020, Sec. 6 and 9.1]. Older pages are denser and less illustrated, so this gap mixes layout, period and print quality.
- What helps: Chronicling Germany uses a region-then-line pipeline (layout segmentation, then baseline detection, then line OCR); its baseline detector reaches F1 0.917 at IoU > 0.7 [Schultze 2025, Table 5], and the full pipeline reaches 0.065 character distance in-distribution and 0.080 OoD [Schultze 2025, Table 7]. Reading order in this dataset is assigned automatically and not evaluated [Schultze 2025, Sec. 3].

### 5. Reading order: ReadingBank, LayoutReader and its limits

- ReadingBank: 500,000 English pages from 210,000 Word documents, reading order taken from the DocX XML and word boxes from PDF renderings, split 400k / 50k / 50k [Wang 2021, Sec. 3]. The left-to-right, top-to-bottom heuristic already scores 0.6972 average page-level BLEU on its test set [Wang 2021, Table 1 and Table 2]; ReadingBank does not report results by column count.
- LayoutReader (LayoutLM encoder) reaches 0.9819 BLEU and 1.75 ARD; the layout-only variant 0.9732 BLEU, the text-only UniLM variant 0.8765 [Wang 2021, Table 2]. When trained on ordered input and tested on token-shuffled input, BLEU falls from 0.9819 to 0.1783 [Wang 2021, Tables 3 and 4, r = 0%]: the model leans on the input order it was given.
- On other layout families, a LayoutReader-type baseline (described as LayoutLMv3-based, fine-tuned on 500k samples; checkpoint not named) drops from 0.988 BLEU-4 on single-column OmniDocBench pages to 0.831 on double and 0.595 on three-column pages, and from 0.844 on regular to 0.656 on complex DocBench-100 pages [Liu 2025, Tables 4 and 5, Sec. 5.2].
- Hierarchical models: Detect-Order-Construct predicts objects, their reading order and a document tree jointly and reports reading-order REDS of 0.9319 on text regions of Comp-HRDoc against 0.7741 for a re-implemented relation baseline [Wang 2024, Table 6]. Comp-HRDoc is built from HRDoc-Hard (scientific papers), so this does not test newspapers or magazines [Wang 2024, Sec. on Comp-HRDoc].

### 6. Table structure across domains

- PubTables-1M contains nearly one million tables from scientific articles, with a canonicalisation step against over-segmentation [Smock 2022, abstract].
- TATR, same architecture throughout: trained on FinTabNet.a1 it reaches 0.787 exact-match accuracy (Acc_Con) on its own test set but 0.417 on the original ICDAR-2013; trained on PubTables-1M it reaches 0.8326 in-domain and 0.647 / 0.753 on original / corrected ICDAR-2013; trained on PubTables-1M + aligned FinTabNet.a6 it reaches 0.810 on corrected ICDAR-2013 [Smock 2023, Tables 3, 4 and 5]. GriTS_Con moves much less (0.9796 in-domain against 0.9390 on ICDAR-2013 for FinTabNet.a1) [Smock 2023, Tables 4 and 5]. The authors attribute most of the gain to canonicalising annotations, i.e. to label consistency rather than layout [Smock 2023, abstract].
- On OmniDocBench tables, rotated tables are the largest structural failure: RapidTable 25.2 with rotation against 83.7 without; GOT-OCR 8.5 against 76.3 [Ouyang 2025, Table 7]. Merged cells cost between 4.6 (PaddleOCR, 70.6 against 75.2) and 19.7 points (InternVL2-8B, 58.7 against 78.4) across the six listed models [Ouyang 2025, Table 7]. The caption does not name the metric; Sec. 4.3 says tables are scored with TEDS and normalised edit distance [Ouyang 2025, Table 7 and Sec. 4.3].
- Historical tables (GloSAT, 500 logbook pages, Cascade R-CNN): table detection transfers well (CascadeTabNet without fine-tuning, F1 0.98), but cell structure does not: individual-cell weighted F1 is 0.05 without post-processing and 0.39 with it; coarse-segment annotation lifts it to 0.37 and 0.75 [GloSAT repo README, results tables; Ziomek 2021, abstract]. The paper's abstract states that post-processing strongly affects performance and that table type matters more than page style [Ziomek 2021, abstract]. Numbers here come from the repository README, which says it uses the same checkpoints as the HIP 2021 paper.
- TableVision (historical election returns) reports that the best open-source reader reproduced 99.0% of digits but placed only 83.7% in the correct cell on seven clean panels, and Amazon Textract filed 1 of 1,494 figures correctly on three degraded 1888 pages, against 99.2% for their sum-check method [Zhou 2026, abstract]. Only the abstract was read.

### 7. Methods that help (across the findings)

- Training data covering many layout families narrows cross-family gaps (DocLayNet-trained 78 to 59, against PubLayNet-trained 93 to 30) [Pfitzmann 2022, Table 5].
- Explicit structure handling for ordering: hierarchical masking of spanning elements [Liu 2025, Tables 4 and 5]; joint detect-order-construct trees [Wang 2024, Table 6].
- Region-then-line pipelines on newspapers keep text quality on unseen titles (character distance 0.065 iD, 0.080 OoD) [Schultze 2025, Table 7].
- Label alignment across table datasets matters as much as more data [Smock 2023, Table 5 and abstract]; coarser target units and post-processing matter for historical tables [GloSAT repo README].

## Results table

Gap = (easier or in-domain score) minus (harder or cross-domain score) for higher-is-better metrics; (harder) minus (easier) for edit distances. Absolute points in the printed unit. All pairs are from one paper, one model and one metric.

| Train data | Test data or layout subset | Score (easy / hard) | Gap | Metric | Conditions | Source, location |
| --- | --- | --- | --- | --- | --- | --- |
| PubLayNet | PubLayNet test / DocLayNet test | 93 / 30 | 63 | mAP@0.5:0.95, common labels (Figure, Sec-header, Table, Text) | Mask R-CNN R50; labels down-mapped before training | [Pfitzmann 2022, Table 5] |
| DocLayNet | DocLayNet test / PubLayNet test | 78 / 59 | 19 | same | same | [Pfitzmann 2022, Table 5] |
| DocLayNet (page-wise split) vs document-wise split | DocLayNet, 11 classes | 84 / 72 | 12 (overestimate) | mAP@0.5:0.95 | Mask R-CNN R50 | [Pfitzmann 2022, Table 4] |
| DocLayNet train only | ICDAR 2023 test: Patents / Others | 0.70 / 0.35 | 0.35 | mAP per category (competition metric) | YOLOv5-m baseline, 1024x1024, from scratch, 80 epochs | [Auer 2023, Table 1] |
| DocLayNet (+ team-specific data) | ICDAR 2023 test: Patents / Others | 0.84 / 0.62 | 0.22 | same | winning team docdog; ensemble details per team | [Auer 2023, Table 1] |
| unstated in table | OmniDocBench layout: academic / newspaper | 66.13 / 23.65 | 42.48 | mAP (IoU range unstated) | DiT-L (ViT-L) | [Ouyang 2025, Table 6] |
| unstated (synthetic pre-training per paper) | OmniDocBench layout: academic / newspaper | 64.64 / 57.54 | 7.10 | same | DocLayout-YOLO v10m | [Ouyang 2025, Table 6] |
| n/a (general VLM) | OmniDocBench reading order: single / complex | 0.066 / 0.394 | 0.328 | normalised edit distance, lower better | Qwen2-VL-72B, end-to-end | [Ouyang 2025, Table 5] |
| n/a (general VLM) | OmniDocBench reading order: single / three-column | 0.082 / 0.682 | 0.600 | same | InternVL2-76B | [Ouyang 2025, Table 5] |
| n/a (pipeline) | OmniDocBench reading order: double / complex | 0.101 / 0.385 | 0.284 | same | MinerU (version of early 2025) | [Ouyang 2025, Table 5] |
| n/a (general VLM) | OmniDocBench text: academic / newspaper | 0.085 / 0.676 | 0.591 | text edit distance, lower better | Qwen2-VL-72B | [Ouyang 2025, Table 3] |
| 500k samples (LayoutLMv3-based; checkpoint unstated) | OmniDocBench reading order: single / three-column | 0.988 / 0.595 | 0.393 | BLEU-4 | text blocks only; GT vs detected blocks unstated | [Liu 2025, Table 5] |
| none (rule-based) | OmniDocBench reading order: single / double | 0.895 / 0.695 | 0.200 | BLEU-4 | XY-cut; same protocol caveat | [Liu 2025, Table 5] |
| ReadingBank (ordered input, r = 0%) | ReadingBank test, ordered / shuffled input | 0.9819 / 0.1783 | 0.8036 | average page-level BLEU | LayoutReader (LayoutLM base) | [Wang 2021, Tables 3 and 4] |
| Chronicling Germany train (Kölnische Zeitung + others) | iD test / OoD newspapers: table | 0.90 / 0.67 | 0.23 | pixel F1 per class | U-Net, ResNet-50 encoder, 512x512 crops at 0.5 scale | [Schultze 2025, Table 4 "iD only", Table 10] |
| same | iD / OoD: header | 0.80 / 0.40 | 0.40 | same | same | [Schultze 2025, Tables 4 and 10] |
| same | iD / OoD: paragraph | 0.95 / 0.90 | 0.05 | same | same | [Schultze 2025, Tables 4 and 10] |
| US newspapers (American Stories) | Chronicling Germany iD / OoD: table | 0.45 / 0.16 | 0.29 | pixel F1 | YOLOv8 pipeline of Dell et al., zero-shot | [Schultze 2025, Tables 4 and 10] |
| Beyond Words (WWI-era) | validation / pages 1850–1875 | 75.1 / 12.1 | 63.0 | AP, one class (Table 2: COCO 0.5:0.95; Table 4 IoU unstated) | Faster R-CNN R50-FPN | [Lee 2020, Tables 2 and 4] |
| FinTabNet.a1 | FinTabNet.a1 test / ICDAR-2013 original | 0.787 / 0.417 | 0.370 | Acc_Con (exact match) | TATR | [Smock 2023, Tables 4 and 5] |
| FinTabNet.a1 | same | 0.9796 / 0.9390 | 0.0406 | GriTS_Con | TATR | [Smock 2023, Tables 4 and 5] |
| PubTables-1M | PubTables-1M test / ICDAR-2013 corrected (a3) | 0.8326 / 0.753 | 0.080 | Acc_Con | TATR, "current" training procedure | [Smock 2023, Tables 3 and 5] |
| n/a (OCR-based) | OmniDocBench tables: without / with rotation | 83.7 / 25.2 | 58.5 | metric unstated in caption (TEDS or edit distance per Sec. 4.3) | RapidTable | [Ouyang 2025, Table 7] |
| GloSAT (fine-tuned) | GloSAT: coarse segments / individual cells | 0.75 / 0.39 | 0.36 | weighted F1 | Cascade R-CNN + post-processing, without automatic table detection | [GloSAT repo README] |

## Tools and code

| Tool or resource | Repository | Licence | Note |
| --- | --- | --- | --- |
| OmniDocBench (data + evaluation, layout and page-type attributes) | https://github.com/opendatalab/OmniDocBench | Apache-2.0 (GitHub API) | per-attribute scoring is what gives the column breakdowns above |
| DocLayNet | https://github.com/DS4SD/DocLayNet | GitHub reports NOASSERTION; check the repo/data card | page metadata includes document category, so per-category scoring is possible |
| Table Transformer (TATR), PubTables-1M, FinTabNet.c / ICDAR-2013.c alignment | https://github.com/microsoft/table-transformer | MIT | [Smock 2022; Smock 2023] |
| LayoutReader / ReadingBank | https://github.com/microsoft/unilm/tree/master/layoutreader | MIT (unilm repository) | [Wang 2021] |
| Comp-HRDoc (Detect-Order-Construct benchmark) | https://github.com/microsoft/CompHRDoc | MIT | [Wang 2024] |
| Chronicling Germany code / data | https://github.com/Digital-History-Bonn/Chronicling-Germany-Code ; https://gitlab.uni-bonn.de/digital-history/Chronicling-Germany-Dataset | code: EUPL v1.2 (LICENSE file); paper CC BY 4.0 | region-then-baseline-then-OCR pipeline |
| American Stories | https://github.com/dell-research-harvard/AmericanStories | no licence reported by GitHub API; dataset CC BY (version to confirm on the dataset card) | [Dell 2023] |
| Newspaper Navigator | https://github.com/LibraryOfCongress/newspaper-navigator | Unlicense (public domain) | [Lee 2020] |
| GloSAT table dataset and code | https://github.com/stuartemiddleton/glosat_table_dataset | README shows CC BY 4.0 badge; GitHub API reports none | mmdetection 1.2.0, Cascade R-CNN |
| XY-Cut++ | no repository given in the paper | n/a | evaluation script "will be released" [Liu 2025] |

## Open questions

1. No source found prints DocLayNet test mAP per original document category (Financial, Manuals, Scientific, Laws, Patents, Tenders) for a fixed detector. This repository's DocLayNet runs (`runs/20261128-experimenter-*-doclaynet`) could be re-scored per `doc_category` to fill this.
2. OmniDocBench per-column reading-order numbers are only published for early-2025 models; current two-stage parsers (PaddleOCR-VL, MinerU2.5, dots.ocr) report only overall reading-order edit distance. Does the single-to-complex gap shrink for them?
3. XY-Cut++ does not say whether its OmniDocBench and DocBench-100 tables use ground-truth or detected blocks, nor which LayoutReader-type checkpoint it ran; the LayoutReader drop should be re-measured with a named checkpoint on ground-truth blocks.
4. There is no reading-order ground truth for historical newspapers in Chronicling Germany (order is automatic and uncorrected) and American Stories links only headline to first article box; cross-column article continuation remains unevaluated.
5. Cross-domain table numbers (FinTabNet to ICDAR-2013) mix layout, rendering and annotation conventions; [Smock 2023] suggests label alignment dominates. A test that holds annotation style fixed and varies only structure (ruled vs unruled, rotated, merged cells) is missing outside OmniDocBench's small table subset.
6. The Newspaper Navigator period gap (75.1 to 12.1 AP) mixes layout density, print quality and class frequency; no study separates them.

## References

1. **[Ouyang 2025]** L. Ouyang, Y. Qu, H. Zhou, J. Zhu, R. Zhang, Q. Lin, B. Wang, Z. Zhao, M. Jiang, X. Zhao, J. Shi, F. Wu, P. Chu, M. Liu, Z. Li, C. Xu, B. Zhang, B. Shi, Z. Tu, C. He. "OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations." CVPR 2025. DOI 10.1109/CVPR52734.2025.02313; arXiv:2412.07626 (v2 HTML read, table numbers from v2): https://arxiv.org/abs/2412.07626
2. **[Pfitzmann 2022]** B. Pfitzmann, C. Auer, M. Dolfi, A. S. Nassar, P. Staar. "DocLayNet: A Large Human-Annotated Dataset for Document-Layout Analysis." KDD 2022. DOI 10.1145/3534678.3539043; arXiv:2206.01062 (v1 PDF read): https://arxiv.org/abs/2206.01062
3. **[Auer 2023]** C. Auer, A. Nassar, M. Lysak, M. Dolfi, N. Livathinos, P. Staar. "ICDAR 2023 Competition on Robust Layout Segmentation in Corporate Documents." ICDAR 2023, LNCS. DOI 10.1007/978-3-031-41679-8_27; arXiv:2305.14962 (ar5iv HTML read): https://arxiv.org/abs/2305.14962
4. **[Zhong 2019]** X. Zhong, J. Tang, A. Jimeno Yepes. "PubLayNet: Largest Dataset Ever for Document Layout Analysis." ICDAR 2019. DOI 10.1109/ICDAR.2019.00166. Abstract only used.
5. **[Schultze 2025]** C. Schultze, N. Kerkfeld, K. Kuebart, P. Weber, M. Wolter, F. Selgert. "Chronicling Germany: An Annotated Historical Newspaper Dataset." arXiv:2401.16845v4 (revised 13 June 2025); the paper states it was reviewed on OpenReview (forum YHDfqvtye9) but the arXiv page does not name the venue. https://arxiv.org/abs/2401.16845
6. **[Dell 2023]** M. Dell, J. Carlson, T. Bryan, E. Silcock, A. Arora, Z. Shen, L. D'Amico-Wong, Q. Le, P. Querubin, L. Heldring. "American Stories: A Large-Scale Structured Text Dataset of Historical U.S. Newspapers." arXiv:2308.12477v1, 2023 (preprint). https://arxiv.org/abs/2308.12477
7. **[Lee 2020]** B. C. G. Lee, J. Mears, E. Jakeway, M. Ferriter, C. Adams, N. Yarasavage, D. Thomas, K. Zwaard, D. S. Weld. "The Newspaper Navigator Dataset: Extracting Headlines and Visual Content from 16 Million Historic Newspaper Pages in Chronicling America." CIKM 2020. DOI 10.1145/3340531.3412767; arXiv:2005.01583 (v1 HTML read): https://arxiv.org/abs/2005.01583
8. **[Wang 2021]** Z. Wang, Y. Xu, L. Cui, J. Shang, F. Wei. "LayoutReader: Pre-training of Text and Layout for Reading Order Detection." EMNLP 2021. DOI 10.18653/v1/2021.emnlp-main.389; arXiv:2108.11591 (PDF read): https://arxiv.org/abs/2108.11591
9. **[Liu 2025]** S. Liu, Y. Li, J. Wei. "XY-Cut++: Advanced Layout Ordering via Hierarchical Mask Mechanism on a Novel Benchmark." arXiv:2504.10258 (first posted April 2025; v3 of 28 January 2026 read), preprint. https://arxiv.org/abs/2504.10258
10. **[Wang 2024]** J. Wang, K. Hu, Z. Zhong, L. Sun, Q. Huo. "Detect-Order-Construct: A Tree Construction based Approach for Hierarchical Document Structure Analysis." Pattern Recognition, 2024. DOI 10.1016/j.patcog.2024.110836; arXiv:2401.11874 (v2 HTML read): https://arxiv.org/abs/2401.11874
11. **[Smock 2022]** B. Smock, R. Pesala, R. Abraham. "PubTables-1M: Towards comprehensive table extraction from unstructured documents." CVPR 2022. DOI 10.1109/CVPR52688.2022.00459; arXiv:2110.00061. Abstract only used. https://arxiv.org/abs/2110.00061
12. **[Smock 2023]** B. Smock, R. Pesala, R. Abraham. "Aligning Benchmark Datasets for Table Structure Recognition." ICDAR 2023, LNCS. DOI 10.1007/978-3-031-41734-4_23; arXiv:2303.00716 (v2 HTML read): https://arxiv.org/abs/2303.00716
13. **[Ziomek 2021]** J. Ziomek, S. E. Middleton. "GloSAT Historical Measurement Table Dataset: Enhanced Table Structure Recognition Annotation for Downstream Historical Data Rescue." 6th International Workshop on Historical Document Imaging and Processing (HIP@ICDAR 2021). DOI 10.1145/3476887.3476890. Abstract only used (via Semantic Scholar); an open PDF is listed at https://eprints.soton.ac.uk/450279/ but was not read.
14. **[GloSAT repo README]** S. E. Middleton et al. "glosat_table_dataset" repository README, results tables (stated to use the HIP 2021 checkpoints). https://github.com/stuartemiddleton/glosat_table_dataset (read 2026-11-29).
15. **[Zhou 2026]** T. Y. Zhou, J. M. Snyder Jr. "TableVision: Recovering Verified Structure from Historical Tables." arXiv:2610.17448v1, 12 October 2026, preprint. Abstract only used. https://arxiv.org/abs/2610.17448
16. **[Shafait 2008]** F. Shafait, D. Keysers, T. M. Breuel. "Performance Evaluation and Benchmarking of Six-Page Segmentation Algorithms." IEEE TPAMI 30(6):941–954, 2008. DOI 10.1109/TPAMI.2007.70837. Full text not open (OpenAlex: closed); abstract only used.
17. **[Antonacopoulos 2009]** A. Antonacopoulos, D. Bridson, C. Papadopoulos, S. Pletschacher. "A Realistic Dataset for Performance Evaluation of Document Layout Analysis." ICDAR 2009. DOI 10.1109/ICDAR.2009.271. Abstract only used.
18. **[Clausner 2017]** C. Clausner, A. Antonacopoulos, S. Pletschacher. "ICDAR2017 Competition on Recognition of Documents with Complex Layouts – RDCL2017." ICDAR 2017. DOI 10.1109/ICDAR.2017.229. Abstract only used.
