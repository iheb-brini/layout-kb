# Figure manifest: group `domains`

> **Kept files.** After the slides were built, images that no slide uses were removed from this folder to keep the repository small. A row below whose file is absent was gathered and checked but not kept; it can be fetched again from the source in its row. The files in use are listed in `../README.md`.

Deck section: historical ↔ modern ↔ industrial documents (cross-dataset detection).
Gathered 2026-11-29 under `FIGURE_RULES.md`. All licences were read on that date at the URL given.
13 images saved, 5 fact sheets, 2 one-line descriptions (M6Doc and HJDataset pages).

"Overlay drawn" means the dataset's own ground-truth boxes were drawn for this deck with Pillow:
a 3 to 5 px outline, a light fill and the class name on a tag, one colour per class or class group.
Nothing was predicted by a model.

## Images saved

| File | Size (px) | What it shows | Source: paper or dataset, figure number, URL | Licence, and the URL where it was read | Credit line for the slide | Changes made |
| --- | --- | --- | --- | --- | --- | --- |
| `doclaynet-four-categories-gt.png` | 2393 × 764 | Four DocLayNet test pages side by side (financial report, scientific article, patent, manual) with ground-truth boxes, a caption under each page and a class legend | DocLayNet v1.0, `DocLayNet_core.zip` (`PNG/<hash>.png`, `COCO/test.json`), linked from https://github.com/DS4SD/DocLayNet ; the four pages are the next four rows | CDLA-Permissive-1.0, https://github.com/DS4SD/DocLayNet/blob/main/LICENSE ⚑1 | Pages and labels: DocLayNet (Pfitzmann et al., KDD 2022), CDLA-Permissive-1.0. Boxes drawn for this deck. | Composite made for this deck. Each page restored from the dataset's 1025 × 1025 square to its original aspect ratio, scaled to 640 px high; overlay drawn without name tags; captions and legend added in DejaVu Sans |
| `doclaynet-financial-gt.png` | 792 × 1025 | Financial report page: notes to financial statements with three tables. 15 boxes | DocLayNet v1.0 test, image id 863, `PNG/4d3f8bbbd4cdec7708fcc28daf59866f34e8473659014969d6cd3039a6a40a00.png` (`TSX_KMP_2013.pdf`, page 86), same archive | as above ⚑1 | DocLayNet test page (financial report), CDLA-Permissive-1.0. Ground-truth boxes drawn for this deck. | Pulled as a single zip member by HTTP range request. Width resized 1025 → 792 to restore the original 612 × 792 pt page (size read from `JSON/<hash>.json` in `DocLayNet_extra.zip`); overlay drawn |
| `doclaynet-scientific-gt.png` | 725 × 1025 | Scientific article page, two columns, with two pictures, captions and formulas. 18 boxes | DocLayNet v1.0 test, image id 2527, `PNG/9accd8daea3e8e07653a49057fd9c8f745b92695ce3d29716604d98199374f8b.png` (`1001.2538.pdf`, page 1) | as above ⚑1 | DocLayNet test page (scientific article), CDLA-Permissive-1.0. Ground-truth boxes drawn for this deck. | As above; width 1025 → 725 (original 595 × 842 pt); overlay drawn |
| `doclaynet-patent-gt.png` | 792 × 1025 | US patent front page: barcode, bibliographic fields as list items, one table. 29 boxes | DocLayNet v1.0 test, image id 4903, `PNG/2cc367a84acd69867a68777fff6c4f36aab9632021a60f194dd1dc89788dba0d.png` (`7335411_AdobeOCR.pdf`, page 0) | as above ⚑1 | DocLayNet test page (patent), CDLA-Permissive-1.0. Ground-truth boxes drawn for this deck. | As above; width 1025 → 792 (original 612 × 792 pt); overlay drawn |
| `doclaynet-manual-gt.png` | 1025 × 802 | Product manual, landscape spread: index table, section headers, list items, a labelled product picture. 26 boxes | DocLayNet v1.0 test, image id 4176, `PNG/40cd8e32b5bb90a96faee3e25959aca9ca0645132a6a37263ef82bc6c932b174.png` (`Microscope_Manual.pdf`, page 1) | as above ⚑1 | DocLayNet test page (manual), CDLA-Permissive-1.0. Ground-truth boxes drawn for this deck. | As above; height 1025 → 802 (original 782 × 612 pt); overlay drawn |
| `publaynet-pmc3976938-p3-gt.png` | 1202 × 1584 | One PubLayNet page with its five-class ground truth (text, title, table, figure; no list on this page). The figure and table captions are labelled "text", which shows the label mismatch with DocLayNet's "Caption" | PubLayNet sample `examples/PMC3976938_00002.jpg` and `examples/samples.json`, https://github.com/ibm-aur-nlp/PubLayNet/tree/master/examples . The page is page 3 of Ohki and Shinogami, Int. J. Otolaryngology 2014, DOI 10.1155/2014/835790 | Page image: CC BY 3.0, read in the article's licence element at https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3976938/fullTextXML . Annotations: CDLA-Permissive-1.0, https://github.com/ibm-aur-nlp/PubLayNet/blob/master/LICENSE.md | Page: Ohki & Shinogami, Int. J. Otolaryngol. 2014, CC BY 3.0, as distributed in PubLayNet (Zhong et al., ICDAR 2019). Labels: PubLayNet, CDLA-Permissive-1.0. Boxes drawn for this deck. | Upscaled 2× with Lanczos from 601 × 792 so the boxes and tags stay sharp; overlay drawn; saved as PNG |
| `d4la-invoice-gt.jpg` | 1603 × 2000 | D4LA test page, type "invoice": a scanned invoice with punch holes, a stamp and handwriting. 20 boxes in 11 of the 27 classes (RegionKV, Table, DocTitle…) | D4LA, `D4LA.zip`: `test_images/invoice_92872555.png`, `json/test.json` (image id 1164), https://modelscope.cn/datasets/damo/D4LA | Apache License 2.0, in the dataset record's README front matter and the `License` field of https://www.modelscope.cn/api/v1/datasets/damo/D4LA ⚑2 ⚑3 | D4LA test page (Da et al., ICCV 2023), Apache-2.0; scan from RVL-CDIP. Ground-truth boxes drawn for this deck. | Pulled as a single zip member by HTTP range request (archive is 1.39 GB). Resized 1728 × 2156 → 1603 × 2000; overlay drawn; saved as JPEG, quality 88 |
| `d4la-budget-gt.jpg` | 1553 × 2000 | D4LA test page, type "budget": a typewritten budget sheet labelled as RegionList blocks, not as a table. 15 boxes | D4LA, `test_images/budget_2022882846_2022882847.png`, `json/test.json` (image id 878), same record | as above ⚑2 | D4LA test page (Da et al., ICCV 2023), Apache-2.0; scan from RVL-CDIP. Ground-truth boxes drawn for this deck. | As above; resized 2560 × 3296 → 1553 × 2000; overlay drawn; JPEG, quality 88 |
| `layoutparser-fig4-historical-japanese.jpg` | 2050 × 937 | A historical Japanese document with vertical text: (a) detected columns and tokens in coloured boxes, (b) the page re-arranged for OCR. It is LayoutParser's own use case, not an HJDataset page | Shen et al., "LayoutParser", arXiv 2103.15348v2, Figure 4, https://arxiv.org/html/2103.15348v2/figures/teikoku-example-combined.png | CC BY 4.0, https://arxiv.org/abs/2103.15348 ⚑4 | Figure 4 of Shen et al., arXiv 2103.15348, CC BY 4.0. | Converted from PNG (1.76 MB, over the limit) to JPEG, quality 92. Not cropped or resized |
| `doclayout-yolo-2026-fig2-mesh-candidate-bestfit.png` | 2033 × 752 | Mesh-candidate BestFit synthesis: initial pages and annotations, element pool, layout generation by mesh-grid filling | Zhao et al., DocLayout-YOLO (2026), arXiv 2610.28171v1, Figure 2. Copied from `presentations/dla-2025-2026/figures/doclayout-yolo-fig2.png` | CC BY 4.0, https://arxiv.org/abs/2610.28171 (re-read today) | Figure 2 of Zhao et al., arXiv 2610.28171, CC BY 4.0. Unmodified. | None (file copy, renamed) |
| `doclayout-yolo-2026-fig3-synthetic-pages.png` | 1831 × 1012 | Six generated layouts and the six rendered synthetic pages (one, two and multi column; newspaper, paper, magazine) | Same paper, Figure 3, page 4 of the PDF (`data/papers/arxiv-2610.28171.pdf`, v1) | CC BY 4.0, https://arxiv.org/abs/2610.28171 | Figure 3 of Zhao et al., arXiv 2610.28171, CC BY 4.0. | Cropped from the PDF page with `pdftoppm` at 600 dpi (the HTML copy is only 537 px wide); white margin trimmed to 12 px |
| `doclayout-yolo-2026-fig4-pala.png` | 2043 × 735 | Page-Axis Layout Attention: a query token attends along a horizontal and a vertical branch | Same paper, Figure 4. Copied from `presentations/dla-2025-2026/figures/doclayout-yolo-fig4.png` | CC BY 4.0, https://arxiv.org/abs/2610.28171 | Figure 4 of Zhao et al., arXiv 2610.28171, CC BY 4.0. Unmodified. | None (file copy, renamed) |
| `heron-fig1-map-vs-runtime.png` | 2400 × 1600 | Docling layout models: mAP against inference time for heron, heron-101, the egret models and the old Docling model, on three devices | Livathinos et al., arXiv 2509.11720v1, Figure 1. Copied from `presentations/dla-2025-2026/figures/heron-fig1.png` | CC BY 4.0, https://arxiv.org/abs/2509.11720 (re-read today) | Figure 1 of Livathinos et al., arXiv 2509.11720, CC BY 4.0. | Resized 3300 × 2200 → 2400 × 1600 (Lanczos) to meet the 2400 px limit |

### Licence flags (⚑)

1. **DocLayNet pages.** The dataset is released under CDLA-Permissive-1.0, but the pages come from third-party documents (a company annual report, an arXiv paper, a US patent, a manufacturer's manual). The manual page shows a brand name and a product photo. The credit names the dataset, as the earlier history deck did.
2. **D4LA pages.** The ModelScope record states Apache-2.0 for the dataset. The scans come from RVL-CDIP (tobacco-litigation documents); the record says nothing separate about the scans.
3. **`d4la-invoice-gt.jpg` shows a named person and a handwritten signature** (2002 business invoice). If that is unwanted on a slide, use `d4la-budget-gt.jpg`, which shows only organisation names.
4. **LayoutParser Figure 4.** The paper is CC BY 4.0 and its authors also made HJDataset. The scanned page inside the figure keeps its holder's terms; the paper does not state them.

### Checked and not taken

- **Branch `claude/dla-history-deck-714ebc`** holds only `README.md`, `outline.md` and `sources.md`: no image files. Its DocLayNet pages were uploaded to the artifact, not committed. The pages above were fetched again from the dataset.
- **DocLayout-YOLO 2026, Figures S10 (M6Doc) and S11 (HJDataset)**, arXiv 2610.28171v1: the paper is CC BY 4.0, but M6Doc pages are CC BY-NC-ND 4.0 and HJDataset's images are withheld by its authors for copyright reasons. Not saved. URLs, if the owner decides otherwise: `https://arxiv.org/html/2610.28171v1/det_m6doc.png`, `…/det_hjdataset.png`. Figure S9 (D4LA) was not needed, since D4LA pages are above.
- **D4LA record image `d4la.jpg`**: a picture of the paper's Tables 3 and 4 (class counts). Not saved; the class list is in fact sheet 5.
- **DocLayout-YOLO repository** (AGPL-3.0) and **SFDLA repository** (`sfdla_overview.svg`, no licence): not taken. AGPL is not among the licences the rules list, and the 2026 paper's CC BY figures cover the same content.

### M6Doc and HJDataset pages (not reusable): one-line descriptions

- **M6Doc** (CC BY-NC-ND 4.0, "non-commercial research purposes", https://github.com/HCIILAB/M6Doc README, section "License"): pages are a mix of born-digital PDFs, scans and phone photographs of textbooks, test papers, magazines, newspapers, notes, books and scientific articles in Chinese and English, labelled with 74 fine classes such as "first-level question number", "headline", "byline" and "drop cap".
- **HJDataset** (annotations Apache-2.0; images not released "due to some copyright issues", https://github.com/dell-research-harvard/HJDataset README): yellowed scans of a 1953 Japanese biographical directory, each page a frame of horizontal rows filled with dense vertical text blocks, labelled Page Frame, Row, Title Region, Text Region, Title, Subtitle and Other.

## Not reusable: fact sheets

### 1. DocLayout-YOLO, first paper (Zhao et al., arXiv 2410.12628v1): DocSynth-300K and GL-CRM

Licence: arXiv non-exclusive (https://arxiv.org/abs/2410.12628). The synthesis idea is also shown in the reusable `doclayout-yolo-2026-fig2-mesh-candidate-bestfit.png`.

**What the figures show.** Figure 2: how Mesh-candidate BestFit builds a synthetic page. Figures 4 and 5: the Controllable Receptive Module and where it sits in the backbone.

**Synthesis, input to output**
1. Start from the M6Doc test set: about 2,800 pages, 74 element categories (Sec. 3.1).
2. Cut the pages into elements and build one pool per category; augment categories with fewer than 100 elements (Sec. 3.1, Fig. 2 A).
3. For a blank page, draw a candidate set by stratified sampling on element size and place one element at random (Sec. 3.2 step 1).
4. Build a mesh grid from the current layout and drop the cells that overlap placed elements (Sec. 3.2 step 2).
5. For each candidate, search the valid cells for the candidate-cell pair with the highest fill rate; place it and remove it from the set (Sec. 3.2 step 3, Fig. 2 B).
6. Repeat 4 and 5 until no pair fits, then scale each element randomly about its centre. Output: DocSynth-300K (Sec. 3.2 step 4, Fig. 3).

**Detector, input to output**
1. YOLO-v10m backbone with its bottlenecks replaced by GL-CRM ("v10m++") (Table 2).
2. CRM: one weight-shared convolution applied at several dilation rates, the outputs concatenated, gated by a learned 0-to-1 mask, and added back to the input (Sec. 4.1, Eqs. 1-4, Fig. 4).
3. Shallow stage: CRM with kernel 5, dilations 1, 2, 3 (whole-page scale). Middle stage: kernel 3, dilations 1, 2, 3 (block scale). Deep stage: plain bottleneck (Sec. 4.2, Fig. 5).

**Numbers for the slide**
- Pre-training: longer side 1600 px, batch 128, 30 epochs; DocLayNet fine-tuning at 1120 px (Sec. 5.3).
- 70.3 mAP on D4LA and 79.7 mAP on DocLayNet (Table 2); 85.5 FPS on one A100 (Table 3).
- Pre-training alone moves DocLayNet from 76.7 to 79.3 mAP (Table 1).

### 2. SFDLA / DLAdapter (Tewes et al., arXiv 2503.18742v2, ICDAR 2025)

Licence: arXiv non-exclusive (https://arxiv.org/abs/2503.18742); Springer LNCS version of record; the repository https://github.com/s3setewe/sfdla-DLAdapter has no licence.

**What the figure shows.** Figure 5: a student detector and two teacher copies adapting to unlabelled target pages, with no source data.

**Method, input to output**
1. Input: a detector trained on the source domain and unlabelled target pages only. Student, dynamic teacher and static teacher all start from the source weights (Sec. 4, Algorithm 1 line 1).
2. Both teachers predict on a weakly augmented target page (Algorithm 1 lines 3-4, Fig. 5).
3. Consensus pseudo-labels: boxes that match in IoU and class across the two teachers get high confidence, unmatched boxes get low confidence; then a score threshold and NMS (Sec. 4.2).
4. The student trains on the strongly augmented page against the pseudo-labels, with RPN and ROI losses plus distillation, feature, entropy and contrastive losses (Algorithm 1 lines 6-14).
5. The dynamic teacher is updated by EMA every 2,000 iterations, the static teacher once per epoch (Sec. 4.1, Algorithm 1 lines 17-21).
6. Output: the adapted student.

**Numbers for the slide**
- Faster R-CNN, ResNet-50 backbone, Detectron2; source model trained for 50k iterations (Sec. 5.1).
- 0.198 s per image, 1,502 MB peak memory (Sec. 5.1).
- PubLayNet → DocLayNet, 4 classes: 36.15 → 40.36 mAP50, oracle 70.85 (Table 2).

### 3. Cross-domain document object detection (Li et al., CVPR 2020, arXiv 2003.13197v1)

Licence: arXiv non-exclusive (https://arxiv.org/abs/2003.13197); IEEE version of record. The repository https://github.com/kailigo/cddod is MIT but contains no figure.

**What the figure shows.** Figure 2: an FPN detector with three alignment modules attached during training.

**Method, input to output**
1. Input: labelled source pages and unlabelled target pages, through an FPN detector with a ResNet-101 backbone (Sec. 4.1).
2. Feature Pyramid Alignment (FPA): four per-pixel domain classifiers, one on each pyramid level P1 to P4, trained adversarially through a gradient reversal layer (Sec. 4.2, Fig. 2).
3. Region Alignment (RA): one domain classifier on the region proposals, with focal loss so that hard-to-align proposals count more (Sec. 4.3).
4. Rendering Layer Alignment (RLA): an auxiliary segmentation head predicts a mask built from the PDF's rendering layers, with three classes: background, text, raster (Sec. 4.4, Fig. 3).
5. Train on the sum: detection loss + λ1·FPA + λ2·RA + λ3·RLA (Sec. 4.5, Eq. 6).
6. At inference the three modules are removed; the output is the plain FPN's boxes (Sec. 4.5).

**Numbers for the slide**
- λ1 = λ2 = 0.1, λ3 = 0.01, focal γ = 5.0; shorter image side 600 px; metric mAP at IoU 0.5 (Sec. 5, implementation details).
- Ablation, Legal → PubMed: 64.9 source-only, 66.5 with FPA, 68.6 with FPA + RA, 70.7 with all three (Table 2).
- Target-trained oracle for the same pair: 86.1 (Table 5).

### 4. TransDLANet, from the M6Doc paper (Cheng et al., CVPR 2023, arXiv 2305.08719v2)

Licence: arXiv non-exclusive (https://arxiv.org/abs/2305.08719); IEEE version of record; the dataset itself is CC BY-NC-ND 4.0, so the paper's example pages (Figures 1 and 3) are not reusable either.

**What the figure shows.** Figure 2: a query-based instance-segmentation pipeline for layout regions.

**Method, input to output**
1. A CNN backbone extracts page features (Sec. 5, Fig. 2).
2. RoIAlign pulls features for a fixed set of query vectors (Sec. 5).
3. A Transformer encoder, without position encoding, runs self-attention over the query embeddings, with an adaptive element-matching mechanism (Sec. 5).
4. A dynamic decoder fuses each query with the features of its box region (Sec. 5).
5. Three MLP branches with shared parameters output class confidence, box and mask (Sec. 5, Fig. 2 caption).
6. Steps 2 to 5 repeat for K iterations to refine each region (Sec. 5).

**Numbers for the slide**
- Backbone ResNet-101 pre-trained on ImageNet; 500 epochs; shortest side 704 to 896 px, longest side at most 1333 px (Sec. 6.2).
- 64.5 mAP on M6Doc (Abstract; Table 3).
- Cross-dataset on common labels: PubLayNet → M6Doc 94.49 → 12.43 mAP (Appendix C, Table 5).

### 5. Class lists: the DocLayNet paper's figures (Pfitzmann et al., KDD 2022, arXiv 2206.01062v1) and D4LA

Licence: arXiv non-exclusive (https://arxiv.org/abs/2206.01062). Crossref lists CC BY 4.0 for the ACM version of record (https://api.crossref.org/works/10.1145/3534678.3539043), but the ACM article page was not opened and the PDF's first page carries the standard ACM permission notice, so no figure was taken from the paper. The DocLayNet pages above replace its Figure 1.

**What to draw instead.** A three-column table of class vocabularies, as text:
1. PubLayNet, 5 classes: text, title, list, table, figure (`examples/samples.json`, field `categories`).
2. DocLayNet, 11 classes: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text, Title (`COCO/test.json`, field `categories`; paper Sec. 3).
3. D4LA, 27 classes: DocTitle, ParaTitle, ParaText, ListText, RegionTitle, Date, LetterHead, LetterDear, LetterSign, Question, OtherText, RegionKV, RegionList, Abstract, Author, TableName, Table, Figure, FigureName, Equation, Reference, Footer, PageHeader, PageFooter, Number, Catalog, PageNumber (`json/test.json`, field `categories`).
4. M6Doc, 74 classes (paper Sec. 3); too many to list on a slide.

**Numbers for the slide**
- DocLayNet test split by category: financial reports 1,755 pages, scientific articles 943, manuals 802, laws and regulations 784, patents 442, government tenders 273; total 4,999 (counted today in `COCO/test.json`, field `doc_category`).
- D4LA: 12 document types; the test split has 2,224 annotated pages (counted today in `json/test.json`).
- Same DocLayNet pages, different label sets: 72 mAP with 11 classes, 78 with 5 PubLayNet-like classes (paper Table 3, as cited in `research/domain-transfer/sections/historical-modern-industry.md`).
