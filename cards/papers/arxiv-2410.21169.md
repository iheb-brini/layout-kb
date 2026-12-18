---
id: paper/arxiv-2410.21169
type: paper
title: "Document Parsing Unveiled: Techniques, Challenges, and Prospects for Structured Information Extraction"
aliases: ["Document Parsing Unveiled: Techniques, Challenges, and Prospects for Structured Data Extraction", "Zhang et al. document parsing survey"]
blocks: [B0, B1, B2, B5, B6]
status: found
scope: in
sources:
  - url: https://arxiv.org/pdf/2410.21169v5   # s1
    where: "Full text of arXiv v5 (4 Apr 2026), 46 pages (28 main + references, 11 appendix pages with own numbering), read in full on 2026-12-19. Page numbers below are PDF page numbers; location given on each line."
  - url: https://export.arxiv.org/api/query?id_list=2410.21169   # s2
    where: "arXiv API record fetched 2026-12-19: title, authors, published 2024-10-28, latest version v5 updated 2026-04-04, primary category cs.MM"
links: [concept/document-parsing, metric/coco-map, metric/pageiou, metric/teds, metric/teds-s, metric/reading-order-edit-distance, metric/omnidocbench-overall, dataset/omnidocbench-v1-5, dataset/publaynet, dataset/docbank, dataset/d4la, dataset/prima-lad, dataset/pubtables-1m, method/doclayout-yolo, method/pp-doclayout, method/mineru2-5, method/paddleocr-vl, method/glm-ocr, method/dots-ocr, paper/arxiv-2509.22186, paper/arxiv-2510.14528, paper/arxiv-2603.10910, paper/arxiv-2512.02498, paper/arxiv-2503.17213]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

Bibliographic record: Qintong Zhang, Bin Wang, Victor Shea-Jay Huang, Junyuan Zhang, Zhengren Wang, Hao Liang, Conghui He, Wentao Zhang; arXiv 2410.21169, first posted 2024-10-28, v5 dated 2026-04-04 [s2]
Title differs by version of record: the arXiv metadata says "... Structured Information Extraction", the v5 PDF title and running header say "... Structured Data Extraction" (p. 1, p. 3 header) [s1] [s2]
The v5 PDF carries an ACM template line "J. ACM 1, 1 (April 2024)" with a placeholder DOI "XXXXXXX.XXXXXXX" and "Manuscript submitted to ACM"; no published venue is stated (p. 1) [s1]
Affiliations: Peking University, Shanghai Artificial Intelligence Laboratory, Beihang University; Conghui He is corresponding author (p. 1) [s1]

## Summary (≤5 lines)

- A survey of document parsing (DP): converting document pages into structured, machine-readable output (Markdown, JSON, HTML, LaTeX) (Abstract and Sec. 2.1, pp. 1, 3) [s1]
- Taxonomy with two paradigms: modular pipeline systems (layout analysis, OCR, formulas, tables, charts, chemical structures) and VLM-based parsers (general-purpose, end-to-end specialized, multi-stage specialized) (Sec. 3.3-3.4, p. 8; Fig. 3, p. 7) [s1]
- Literature selection: about 860 records retrieved, about 680 after deduplication, about 429 after title/abstract screening, 230 retained after full-text review; search window about 1995-2026 (Sec. 3.1.2-3.1.3, p. 6; Fig. 2, p. 6) [s1]
- Appendix collects metrics (IoU, mAP, Page-IoU, edit distance, CDM, TEDS, S-TEDS), benchmarks (Table S1) and dataset lists for DLA, OCR, formulas and tables (Tables S2-S5) (Appendix I-II, pp. 36-42) [s1]
- Table 2 compiles OmniDocBench-v1.5 end-to-end scores for 30 VLM rows (p. 23) [s1]

## Task(s) addressed

- B0/B2: document layout analysis, defined as detecting and classifying elements (text blocks, tables, figures, formulas) and determining their spatial relationships (Sec. 4, p. 9) [s1]
- Fig. 4 splits DLA into "Physical Layout Analysis" (feature map, graph, grid) and "Logical Layout Analysis" (vision, semantic and position features → classes such as Text, Title, Image, Caption, Formula, Abandon); the figure gives labels only, no definitions (Fig. 4, p. 9) [s1]
- B5: table detection and table structure recognition (Sec. 7, pp. 16-20) [s1]
- B6: the layout stage inside VLM parsers (Sec. 9, pp. 22-26) [s1]
- B1: layout metrics and datasets (Appendix I.1, p. 36; Table S2, p. 40) [s1]
- Out of scope here, noted only: OCR (Sec. 5), formula recognition (Sec. 6), chart parsing and chemical structure recognition (Sec. 8) (pp. 12-22) [s1]

## Method

No new method; it is a survey (Sec. 2.2 and 3, pp. 4-8). Layout-relevant content by section: [s1]

- Rule-based DLA (1990s) used handcrafted features and projection-based segmentation and is said to fail on complex layouts; the survey cites no rule-based method by name in Sec. 4 (Sec. 4, p. 9) [s1]
- Since 2020, three directions: visual detection with deep networks, multimodal layout understanding, scalable/efficient learning (Sec. 4, p. 9) [s1]
- CNN detectors: Faster R-CNN and Mask R-CNN adopted for text blocks, tables, figures, citing Oliveira & Viana 2017 [91] (Sec. 4.1.1, p. 9) [s1]
- `method/doclayout-yolo` [176]: YOLO-based, adds a Global-to-Local Controllable Receptive Module for multi-scale detection (Sec. 4.1.1, p. 10) [s1]
- YOLO-DLA [101]: Kernel Weighting Convolution and scale-aware curriculum learning from macro (text, tables, figures) to micro elements (headings, captions, formulas) (Sec. 4.1.1, p. 10) [s1]
- `method/pp-doclayout` [116]: 23 layout categories, "real-time inference speeds exceeding 120 pages per second" (hardware not stated in the survey) (Sec. 4.1.1, p. 10) [s1]
- Transformer backbones: BEiT [8] and DiT [62]; quadratic attention cost on high-resolution pages named as the limitation (Sec. 4.1.2, p. 10) [s1]
- DocSemi [109]: DETR-based semi-supervised teacher-student framework, hybrid one-to-one / one-to-many matching, additive (linear-complexity) attention (Sec. 4.1.2, p. 10; Sec. 4.3, p. 11) [s1]
- Multimodal: LayoutLM [150], LayoutLMv2 [149], LayoutLMv3 [53]; said to depend on reliable text input, with gains shrinking when OCR is poor (Sec. 4.2, pp. 10-11) [s1]
- Grid representations CharGrid [56] and BERTGrid [26]; graph-based DLA [134] (Wang et al., ICDAR 2023) (Sec. 4.2, p. 11) [s1]
- Table detection: Faster R-CNN variants [39, 107, 113], PDF-feature CNN [45], YOLO [52], SparseR-CNN with an Information Coverage Score [145] (Sec. 7.1, pp. 17-18) [s1]
- Table structure recognition grouped as row/column segmentation (top-down), cell-based (bottom-up, incl. GNNs) and image-to-sequence (e.g. MASTER, UniTable, TRivia) (Sec. 7.2.1-7.2.3, pp. 18-20) [s1]
- Multi-stage VLMs: MonkeyOCR's Structure-Recognition-Relation paradigm [68]; `method/mineru2-5` [89] runs layout analysis on a downsampled page, then recognition on high-resolution crops (Sec. 9.3, p. 26) [s1]
- `method/glm-ocr` [29]: PP-DocLayout-V3 for layout, then parallel region-level recognition; 0.4B CogViT encoder + 0.5B GLM decoder (Sec. 9.3, p. 26) [s1]
- `method/paddleocr-vl` [19, 20]: PP-DocLayoutV3 replaces rectangular boxes with multi-point representations for warped/skewed pages (Sec. 9.3, p. 26) [s1]
- `method/dots-ocr` [67]: end-to-end model that jointly models layout and relations across 126 languages (Sec. 9.2, p. 24) [s1]
- RL with layout-aware or reading-order rewards: Logics-Parsing [13], Infinity-Parser (LayoutRL) [128], olmOCR 2 (unit-test rewards) [97] (Sec. 9.2, p. 25) [s1]

## Datasets used

The survey runs no experiments; it lists datasets (Appendix II, pp. 39-42) [s1]

- Table S2 (DLA datasets; columns Class, Instance, Document Type, Language) lists 16 entries: PRImA, BCE-Arabic-v1, DIVA-HisDB, DSSE200, OHG, CORD, FUNSD, PubLayNet, Chn, DocBank, BCE-Arabic, DAD, DocLayNet, D4LA, M6Doc, DocSynth-300K (Table S2, p. 40) [s1]
- Selected Table S2 values as printed: PRImA 10 classes / 305; PubLayNet 5 / 360000; DocBank 13 / 500000; DocLayNet 11 / 80863; D4LA 27 / 11092; M6Doc 74 / 9080 (Table S2, p. 40) [s1]
- Table S1 lists DLA benchmarks with test-sample counts: DocBank 400,000; D4LA 2,224; DocLayNet "80863(train/test/val)"; M6Doc "9080(train/test/val)" (Table S1, p. 38) [s1]
- Text: D4LA has 11,092 noisy images with 27 categories; DocLayNet has 80,863 pages "spanning seven document types" (Appendix I.2, p. 38) [s1]
- M6Doc: PDF, scanned and photographed documents, bilingual, 74 categories, more than 200,000 annotations (Sec. 4.3, p. 11) [s1]
- Early historical DLA datasets named: IMPACT, Saint Gall, GW20; IIT-CDIP with 7 million documents (Appendix II.1, p. 39) [s1]
- Table datasets (Table S5): includes PubTabNet 568000, PubTables-1M 1000000, FinTable 112887, TableBank 417234, ICDAR2013 150, ICDAR2019 2439 (instances as printed) (Table S5, p. 42) [s1]
- OmniDocBench: 9 document types, 981 test samples; v1.5: 1355; Real5-OmniDocBench: 1355 with five disturbances (scanning, warping, screen photography, illumination, skew) (Table S1, p. 38; Appendix I.2, p. 39) [s1]

## Reported results

- All numbers are secondary: Table 2 compiles OmniDocBench-v1.5 scores, with the origin cited only as [29, 92, 143] for the whole table (Sec. 9, p. 22; Table 2, p. 23) [s1]
- Table 2 columns: Data (release month), Param, Overall ↑, TextEdit ↓, FormulaCDM ↑, TableTEDS ↑, TableTEDS_s ↑, R-orderEdit ↓ (Table 2, p. 23) [s1]
- 117 rows in `results/inbox/L-000001.csv`: Overall, TableTEDS, TableTEDS_s and R-orderEdit for 30 model rows (Qwen3.5 has Overall only). TextEdit and FormulaCDM were not taken because OCR and formula recognition are out of scope (Table 2, p. 23) [s1]
- Highest Overall printed: GLM-OCR 94.62, PaddleOCR-VL-1.5 94.50, FireRed-OCR 92.94, PaddleOCR-VL 92.86 (Table 2, p. 23) [s1]
- Lowest R-orderEdit printed: FireRed-OCR 0.041, PaddleOCR-VL-1.5 0.042, PaddleOCR-VL 0.043, MinerU2.5 0.044, GLM-OCR 0.044 (Table 2, p. 23) [s1]
- As printed, the Mistral OCR and OCRFlux-3B rows are identical in all six metric columns (Table 2, p. 23) [s1]
- As printed, Dolphin and Dolphin-1.5 have Param "0.3M" (Table 2, p. 23) [s1]
- The survey's claim from Table 2: specialized end-to-end and multi-stage VLMs "generally outperform" general-purpose VLMs on formula, table and reading-order metrics (Sec. 9, p. 22) [s1]

## Code and weights

- None found: the survey releases no code; it names no repository except tool URLs in references (e.g. appendix ref. [4], pix2tex) (Appendix References, p. 43) [s1]

## Limitations stated by authors

- Pipelines: error cascading, where small layout errors cause severe failures in later OCR or element parsing; hard to optimise end to end (Sec. 10.1, p. 26) [s1]
- Multi-stage VLMs "inevitably" face error propagation; end-to-end VLMs face capacity and stability demands from encoding geometry, text and relations in one sequence (Sec. 10.1, p. 27; Sec. 9.2, p. 25) [s1]
- Open problems: blurred, skewed, watermarked or folded pages; handwritten and historical documents; low-resource languages (Sec. 10.2, p. 27) [s1]
- Data is the main bottleneck; distilling from closed models caps the student at the teacher (Sec. 10.2, p. 27) [s1]
- Benchmarks such as OmniDocBench and OLM-Bench do not cover the variety of documents, and models may overfit to these static sets (Sec. 10.2, pp. 27-28) [s1]
- Fixed IoU thresholds may misalign with perceived layout quality when annotation granularity differs (Appendix I.1, p. 36) [s1]

## Reader's notes (not author statements)

- Two reference lists exist: main references [1]-[186] (pp. 28-35) and appendix references [1]-[97] (pp. 43-46); the same number points to different works (e.g. main [10] = Binmakhashen & Mahmoud 2019, appendix [10] = Da et al. 2023, Vision Grid Transformer) (pp. 28, 43) [s1]
- D4LA appears with 2,224 test samples in Table S1 and 11,092 instances in Table S2; the survey does not reconcile the two (Table S1, p. 38; Table S2, p. 40) [s1]
- DocLayNet is described as spanning "seven document types" in the text and "6" domains in Table S1 (Appendix I.2, p. 38; Table S1, p. 38) [s1]
- In Table S1, PubTabNet cites appendix ref. [75], which is PubTables-1M (Smock et al.); the TEDS paragraph cites [95] (Zhong et al., Image-based table recognition) (Table S1, p. 38; refs [75], [95], pp. 45-46) [s1]
- Sec. 7.2 describes TabNet [3] as a table-recognition model, but ref. [3] is "TabNet: Attentive interpretable tabular learning" (AAAI 2021), a model for tabular data (Sec. 7.2, p. 18; ref. [3], p. 28) [s1]
- Sec. 4.3 cites DocSemi as an ICCV 2025 proceedings paper (ref. [109], p. 32) [s1]

## Leads raised

- Not proposed, already queued: `chase_refs` on this paper (L-000007); Binmakhashen & Mahmoud survey (L-000002); PubLayNet (L-000008); DocLayNet (L-000009); DocBank (L-000010); OmniDocBench (L-000011) (refs. main [10], appendix [36], [59], [60], [96], main [92]) [s1]
- `leads/inbox/L-000001-1.json`: read_paper YOLO-DLA (main ref. [101], p. 32) [s1]
- `leads/inbox/L-000001-2.json`: read_paper DocSemi (main ref. [109], p. 32) [s1]
- `leads/inbox/L-000001-3.json`: read_paper "A Graphical Approach to Document Layout Analysis" (main ref. [134], p. 33) [s1]
- `leads/inbox/L-000001-4.json`: read_paper Kumar & Lehal 2025 DLA review (main ref. [59], p. 30) [s1]
- `leads/inbox/L-000001-5.json`: read_paper Real5-OmniDocBench, arXiv 2603.04205 (appendix ref. [97], p. 46) [s1]
- `leads/inbox/L-000001-6.json`: read_paper DocPTBench, arXiv 2511.18434 (appendix ref. [15], p. 43) [s1]
- `leads/inbox/L-000001-7.json`: read_paper GTE / FinTabNet (appendix ref. [94], p. 46) [s1]
- `leads/inbox/L-000001-8.json`: read_paper The IMPACT dataset of historical document images (appendix ref. [56], p. 45) [s1]
