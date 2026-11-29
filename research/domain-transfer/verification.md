# Verification of the domain-transfer sections

Checked 2026-11-29 against the primary sources. Each table was read from the arXiv HTML (arxiv.org/html/<id>, latest version), and the abstract from arxiv.org/abs/<id>. The section files were not edited.

Result: 11 CONFIRMED, 1 WRONG, 0 UNCHECKABLE.

## Claims

| # | Claim | Verdict | Source location checked | Note |
|---|---|---|---|---|
| 1 | Mask R-CNN trained on PubLayNet: 93 on PubLayNet, 30 on DocLayNet. Trained on DocLayNet: 78 on DocLayNet, 59 on PubLayNet. 11 classes give 72 mAP and 5 classes give 78. | CONFIRMED | arXiv 2206.01062 HTML, Table 5 and Table 3 | Table 5 "total" rows: PLN-trained 93 / 34 (DB) / 30; DLN-trained 59 / 47 / 78. Table 3 "Overall": 72 (11 classes), 73 (6), 78 (5), 77 (4). All values are mAP@0.5-0.95 for Mask R-CNN R50. |
| 2 | TransDLANet trained on PubLayNet: 94.49 in domain, 12.43 on M6Doc. Trained on M6Doc: 64.81 in domain, 62.94 on PubLayNet. | CONFIRMED | arXiv 2305.08719 HTML, supplementary App. C, Table 5 (the supplement restarts table numbering) | mAP@0.5-0.95 on 5 common labels (Text, Title, List, Table, Figure). |
| 3 | Moving between DocLayNet categories costs 14.58–65.60 mAP50. Scientific→Financial: 84.32→18.72. PubLayNet→DocLayNet adaptation: 36.15→40.36, against 70.85 supervised. | WRONG (range only) | arXiv 2503.18742 HTML, Tables 1–2 | Table 1's off-diagonal drops run from **7.39** (Fin→Man) to 65.60 (Sci→Fin), not 14.58–65.60. 14.58 is only the Fin→Sci drop. historical-modern-industry.md line 55 itself gives 7.39 for Financial, so key finding 3 (line 10) contradicts it. The other values are correct: 84.32 / 18.72; Table 2 PLN4→DLN4 Source Only 36.15, Ours (DLAdapter) 40.36, Oracle 70.85 (mAP50). The adaptation is source-free, which is a specific kind of unsupervised adaptation. |
| 4 | HJDataset: 4 labelled pages lift the 1939 directory from 38.959 to 81.638 mAP. | CONFIRMED | arXiv 2004.08686 HTML, Table 5 and Sec. 5 text | Table 5 lists HJDataset zero-shot at 38.959 and HJDataset few-shot at 81.638 (COCO few-shot: 69.925). The text says 12 pages of the 1939 Who's Who were annotated, with 4 used for training and 8 for testing. The in-domain 81.991 is in Table 3 (Faster R-CNN mAP). |
| 5 | RoDLA, DINO (InternImage) on PubLayNet-P: 95.4 clean, 25.8 at Vibration L3, 1.6 at Texture L3, 83.8 at Defocus L3. DocTr++ before Faster R-CNN lowers the four-perturbation average from 68.8 to 41.2 (PubLayNet-P) and from 50.6 to 22.4 (DocLayNet-P). | CONFIRMED | arXiv 2403.14442 HTML, Table 11 and Table 21 | Table 11 DINO row: Clean 95.4; Defocus 95.1/93.7/83.8; Vibration 93.5/70.9/25.8; Texture 1.3/0.9/1.6. Table 21 P-Avg: PubLayNet-P 41.2 with rectification and 68.8 without; DocLayNet-P 22.4 and 50.6 (M6Doc-P 22.1 and 48.5). Table 21 labels the rectifier "DocTr [15]", but reference [15] is Feng et al., "Deep Unrestricted Document Image Rectification" (DocTr++, arXiv 2304.08796), so "DocTr++" is correct. |
| 6 | IndicDLP Table 5, YOLOv10x: English-trained model scores 0.18 on Hindi against 0.45 for a Hindi-trained one; Hindi→Marathi 0.27 against 0.55; all-language training gives 0.50 on English against 0.39 English-only. | CONFIRMED | arXiv 2512.20236 HTML, Table 5 | Matrix values: en→hi 0.18; hi→hi 0.45; hi→mr 0.27; mr→mr 0.55; full IndicDLP→en 0.50; en→en 0.39. Table 5's caption and the Sec. 4.3 text say only "mAP". The [50:95] label is not printed for this table; it is consistent with Tables 6–7. |
| 7 | MDPBench: MinerU-2.5 scores 78.4 end to end on English and 1.3 / 9.0 / 8.6 on Arabic / Hindi / Russian. Its layout PageIoU is 84.8 on English and 89.2 / 87.2 / 88.8 on the other three. | CONFIRMED | arXiv 2603.28130 HTML, Table 2 and Table 4 | Values are for the MinerU-2.5-VLM row (the MinerU-2.5-pipeline row in Table 2 gives different numbers: EN 58.3, AR 1.2, HI 5.3, RU 4.2). Table 4 PageIoU for MinerU-2.5-VLM: EN 84.8, AR 89.2, HI 87.2, RU 88.8. |
| 8 | docExtractor off the shelf: cBAD 2017 F 0.900 (simple), 0.812 (complex); cBAD 2019 F 0.829. After fine-tuning: 0.963, 0.914, 0.925. | CONFIRMED | arXiv 2012.08191 HTML, Tables I and II | "Ours (off-the-shelf)" and "Ours (fine-tuned)" rows, F-val column. The page number (p. 4) was not checked because the HTML has no pagination. |
| 9 | OmniDocBench: Qwen2-VL-72B reading-order edit distance is 0.066 on single-column pages and 0.394 on complex ones. | CONFIRMED | arXiv 2412.07626 HTML (v2), Table 5 | Cells read 0.066/0.048 (Single) and 0.394/0.203 (Complex), as mean/variance. Every listed model is worse on Complex than on Single. |
| 10 | Table Transformer trained on FinTabNet: 0.787 exact match on FinTabNet test and 0.417 on ICDAR-2013. | CONFIRMED | arXiv 2303.00716 HTML, Table 4 and Table 5 | AccCon 0.787 is FinTabNet.a1 trained and tested on FinTabNet.a1 (Table 4). AccC 0.417 is FinTabNet.a1 tested on IC13.a1 (Table 5). Both are the unprocessed (a1) versions. The 0.810 cited nearby is PubTables-1M + FinTabNet.a6 on IC13.a3. |
| 11 | PureDocBench: mean drop of 3.34 points on synthetic degradation and 11.61 on real recapture. | CONFIRMED | arxiv.org/abs/2605.07492 (v2, 27 Sep 2026), abstract | Abstract: "Scores drop by 3.34 points on Digital and 11.61 points on Real on average, relative to Clean", over 58 models. The abstract describes the Real track as "real capture or sharing conditions", which is broader than "recapture". |
| 12 | Real5 skew pages score 48.74 with DocLayout-YOLO and 91.66 with RT-DocLayout (Table 2). Augmentation lifts skew from 77.55 to 91.66 while the clean score moves from 94.39 to 94.50 (Table 3). | CONFIRMED | arXiv 2606.23344 HTML, Table 2 and Table 3 | Table 2 uses PaddleOCR-VL-1.5-0.9B as the recogniser in both rows: DocLayout-YOLO Skew 48.74, RT-DocLayout Skew 91.66. Table 3 compares "bbox+mask, Coupled" without and with DA: OmniDocBench v1.5 O 94.39→94.50; Real5 Skew O 77.55→91.66. |

## Reference checks (3 per section, chosen with a seeded random sample)

arXiv ids were resolved through the arXiv API (export.arxiv.org/api/query) and DOIs through the Crossref API (api.crossref.org/works/<doi>).

| Section | Identifier | Title in section | Resolved title | Match |
|---|---|---|---|---|
| degradation-restoration.md | arXiv 2403.14442 | RoDLA: Benchmarking the Robustness of Document Layout Analysis Models | RoDLA: Benchmarking the Robustness of Document Layout Analysis Models | yes |
| degradation-restoration.md | arXiv 2010.08764 | DE-GAN: A Conditional Generative Adversarial Network for Document Enhancement | DE-GAN: A Conditional Generative Adversarial Network for Document Enhancement | yes |
| degradation-restoration.md | DOI 10.1109/CVPR.2018.00494 | DocUNet: Document Image Unwarping via a Stacked U-Net | DocUNet: Document Image Unwarping via a Stacked U-Net (CVPR 2018) | yes |
| historical-modern-industry.md | arXiv 2410.12628 | DocLayout-YOLO: Enhancing Document Layout Analysis through Diverse Synthetic Data and Global-to-Local Adaptive Perception | same | yes |
| historical-modern-industry.md | arXiv 1908.07836 | PubLayNet: largest dataset ever for document layout analysis | PubLayNet: largest dataset ever for document layout analysis | yes |
| historical-modern-industry.md | arXiv 2610.28171 | DocLayout-YOLO: Axis-Attentive Document Layout Detector with Mesh-Guided Synthetic Pretraining | same | yes |
| languages-scripts.md | DOI 10.1007/978-3-030-86198-8_19 | RASAM – A Dataset for the Recognition and Analysis of Scripts in Arabic Maghrebi | same (LNCS, ICDAR 2021 Workshops) | yes |
| languages-scripts.md | arXiv 2206.01062 | DocLayNet: A Large Human-Annotated Dataset for Document-Layout Analysis | same | yes |
| languages-scripts.md | arXiv 2004.08686 | A Large Dataset of Historical Japanese Documents with Complex Layouts | same | yes |
| layout-structure.md | arXiv 2412.07626 | OmniDocBench: Benchmarking Diverse PDF Document Parsing with Comprehensive Annotations | same | yes |
| layout-structure.md | arXiv 2305.14962 | ICDAR 2023 Competition on Robust Layout Segmentation in Corporate Documents | same | yes |
| layout-structure.md | arXiv 2108.11591 | LayoutReader: Pre-training of Text and Layout for Reading Order Detection | same | yes |
| printed-handwritten.md | arXiv 1804.10371 | dhSegment: A Generic Deep-Learning Approach for Document Segmentation | dhSegment: A generic deep-learning approach for document segmentation | yes (case only) |
| printed-handwritten.md | DOI 10.1109/ICDAR.2017.222 | cBAD: ICDAR2017 Competition on Baseline Detection | same (ICDAR 2017) | yes |
| printed-handwritten.md | arXiv 2012.08191 | docExtractor: An off-the-shelf historical document element extraction | same | yes |

All 15 resolve to the title given.

## Found in passing (outside the sample)

- layout-structure.md, reference 2, gives the DocLayNet title as "...Dataset for Document-Layout **Segmentation**". The arXiv title (2206.01062) is "...Dataset for Document-Layout **Analysis**". The other sections have it right.
