# Sources for the DLA history deck

One line per factual claim on the slides (dates, names, numbers, method descriptions).
Every source was opened on 2026-11-28 and identifiers were confirmed through the arXiv API,
Crossref, OpenAlex or Semantic Scholar. "Reported" numbers are the authors' own; none were reproduced.
Nothing here is taken from `legacy/`.

Access notes:
- arXiv papers: full text read from `https://arxiv.org/pdf/<id>`; page numbers are PDF pages.
- ICDAR competition reports, the PRImA dataset paper, the PAGE paper and the 2013 reading-order paper:
  full text read from the authors' PDFs on `https://www.primaresearch.org/www/assets/papers/`.
- IEEE/Elsevier/Springer papers without an open copy: only the Crossref record and the abstract
  (via OpenAlex or Semantic Scholar) were read; claims from them stay within the title and abstract.
- Nagy & Seth 1984: the UNL repository PDF is behind a bot check, so only its record page and abstract
  were read; the X-Y cut attribution comes from DocBank §7.1 (a secondary statement, marked below).

| # | Slide | Claim | Source | Location |
| --- | --- | --- | --- | --- |
| 1 | what-is | Page understanding steps: geometric layout, text/non-text labels, read order, OCR, logical layout | Haralick, "Document image understanding: geometric and logical layout", CVPR 1994, pp. 385–390, https://doi.org/10.1109/CVPR.1994.323855 | abstract (via OpenAlex W-record for this DOI) |
| 2 | what-is (notes) | PRImA dataset is described as being for physical and logical layout analysis | https://www.primaresearch.org/datasets/Layout_Analysis | "Overview" paragraph |
| 3 | eras | DocLayNet has 80,863 pages; DocBank has 500K pages; PubLayNet over 360 thousand images | see rows 38, 37, 36 | — |
| 4 | top-down | Wong, Casey & Wahl, "Document Analysis System", IBM J. Res. Dev. 26(6):647–656, Nov 1982 | https://doi.org/10.1147/rd.266.0647 | Crossref record |
| 5 | top-down | RLSA: a nonlinear run-length smoothing algorithm segments pages into text and image regions; a linear adaptive classifier separates text from other regions | https://doi.org/10.1147/rd.266.0647 | abstract |
| 6 | top-down | RLSA fills background runs shorter than a threshold between foreground pixels; credited to Wahl et al. 1982 | DocBank, arXiv:2006.01038v3, https://arxiv.org/abs/2006.01038 | §7.1, p. 9 |
| 7 | top-down (notes) | Companion paper: Wahl, Wong & Casey, "Block segmentation and text extraction in mixed text/image documents", CGIP 19(1), May 1982 | https://doi.org/10.1016/0146-664X(82)90168-X | Crossref record |
| 8 | top-down | Nagy & Seth, "Hierarchical representation of optically scanned documents", 1984 | https://digitalcommons.unl.edu/cseconfwork/292 ; OpenAlex https://openalex.org/W8079469 | record page (authors, date 1984) and abstract |
| 9 | top-down | X-Y cut uses projection profiles to cut a document into blocks; credited to Nagy & Seth 1984 (secondary statement) | DocBank, arXiv:2006.01038v3 | §7.1, p. 9 |
| 10 | top-down | Recursive X-Y cut builds an X-Y tree; top-down methods split pages recursively | LayoutLM, arXiv:1912.13318v5, https://arxiv.org/abs/1912.13318 | §2 Related work, p. 7 |
| 11 | top-down | Ha, Haralick & Phillips, "Recursive X-Y cut using bounding boxes of connected components", ICDAR-95 (3rd ICDAR, Montréal), pp. 952–955 | https://doi.org/10.1109/ICDAR.1995.602059 | Crossref record (event field) |
| 12 | top-down | X-Y cut decomposes a page recursively into rectangular blocks; using connected-component boxes instead of pixels greatly cuts computation | https://doi.org/10.1109/ICDAR.1995.602059 | abstract |
| 13 | bottom-up | O'Gorman, "The document spectrum for page layout analysis", IEEE TPAMI 15(11):1162–1173, 1993 | https://doi.org/10.1109/34.244677 | Crossref record |
| 14 | bottom-up | Docstrum: bottom-up nearest-neighbour clustering; measures skew, within- and between-line spacing; finds lines and blocks; independent of skew angle; handles regions of different orientation on one page | https://doi.org/10.1109/34.244677 | abstract |
| 15 | bottom-up | Kise, Sato & Matsumoto, "Document image segmentation as selection of Voronoi edges", DIA 1997, pp. 32–39 | https://doi.org/10.1109/DIA.1997.627089 | Crossref record (title) |
| 16 | bottom-up | Kise, Sato & Iwata, "Segmentation of page images using the area Voronoi diagram", CVIU 70(3):370–382, June 1998 | https://doi.org/10.1006/cviu.1998.0684 | Crossref record (title, date) |
| 17 | background | Breuel, "Two geometric algorithms for layout analysis", DAS 2002, LNCS, pp. 188–199 | https://doi.org/10.1007/3-540-45869-7_23 | Crossref record |
| 18 | background | Breuel, "An algorithm for finding maximal whitespace rectangles at arbitrary orientations for document layout analysis", ICDAR 2003, pp. 66–70 | https://doi.org/10.1109/ICDAR.2003.1227629 | Crossref record (title) |
| 19 | background | Breuel's geometric layout systems are robust to noise and spurious features and apply to many languages and layouts | Breuel, "High performance document layout analysis", 2003, OpenAlex https://openalex.org/W102704617 | abstract |
| 20 | background | Smith, "Hybrid page layout analysis via tab-stop detection", ICDAR 2009, pp. 241–245 | https://doi.org/10.1109/ICDAR.2009.257 | Crossref record |
| 21 | background | Bottom-up hypothesis, tab-stops, column layout, then top-down structure and reading order; C++ source in Tesseract | https://doi.org/10.1109/ICDAR.2009.257 | abstract |
| 22 | rules-limit | Rule-based methods need extensive human effort on rules and sometimes fail to generalise to documents from other sources | LayoutLM, arXiv:1912.13318v5 | §2 Related work, p. 7 |
| 23 | rules-limit | Rule-based heuristics have difficulty with complex documents | DocBank, arXiv:2006.01038v3 | §7.1, p. 9 |
| 24 | rules-limit (notes) | Successful methods are often devised for one application and fine-tuned to their authors' image dataset | ICDAR 2009 Page Segmentation Competition, https://doi.org/10.1109/ICDAR.2009.275 (author PDF: https://www.primaresearch.org/www/assets/papers/ICDAR2009_Antonacopoulos_Competition.pdf) | §1, p. 1 |
| 25 | competitions | 2003: 32 page images, 25% technical articles, 75% magazine pages; 3 methods (DAN, ISI, Océ) | Antonacopoulos, Gatos & Karatzas, ICDAR 2003 pp. 688–692, https://doi.org/10.1109/ICDAR.2003.1227750 (author PDF ICDAR2003_Antonacopoulos_Competition.pdf) | §3 p. 2; §5 pp. 3–4 |
| 26 | competitions | 2005: 26 page images, 30% technical, 70% magazine; four candidate methods | Antonacopoulos, Gatos & Bridson, ICDAR 2005 pp. 75–79, https://doi.org/10.1109/ICDAR.2005.184 (author PDF ICDAR2005_Antonacopoulos_Competition.pdf) | abstract; §3 p. 2 |
| 27 | competitions | 2007: 32 page images, 47% technical, 53% magazine; three candidate methods | Antonacopoulos, Gatos & Bridson, ICDAR 2007 pp. 1279–1283, https://doi.org/10.1109/ICDAR.2007.4377121 (author PDF ICDAR2007_Antonacopoulos_PageSegmentationCompetition.pdf) | abstract; §3 p. 2 |
| 28 | competitions | 2009: 5th edition; dataset from the expanded PRImA dataset; new evaluation that judges merges/splits by reading order; executables submitted | ICDAR 2009 competition, https://doi.org/10.1109/ICDAR.2009.275 | §1 p. 1; §2 p. 2; §4 p. 3 |
| 29 | competitions | 2009: four submitted methods; ABBYY FineReader Engine 8.1 and OCRopus 0.3.1 also evaluated; Tesseract method submitted by Ray Smith | ICDAR 2009 competition, https://doi.org/10.1109/ICDAR.2009.275 | abstract; §5–§6 p. 4 |
| 30 | competitions | 2011: historical documents; 100 images; four submitted methods plus a commercial system; dataset from the IMPACT project | Antonacopoulos, Clausner, Papadopoulos & Pletschacher, ICDAR 2011 pp. 1516–1520, https://doi.org/10.1109/ICDAR.2011.301 (author PDF ICDAR2011_Antonacopoulos_HDLAC.pdf) | abstract; §II p. 2 |
| 31 | competitions | 2013: historical newspapers; 50 newspaper images from IMPACT; five submitted methods plus one commercial and one open-source system | Antonacopoulos, Clausner, Papadopoulos & Pletschacher, ICDAR 2013 pp. 1454–1458, https://doi.org/10.1109/ICDAR.2013.293 (author PDF ICDAR2013_Antonacopoulos_HNLA2013.pdf) | abstract; §II p. 2 |
| 32 | competitions | Reports conclude robust methods are still needed (everyday documents 2003–2009; historical documents/newspapers 2011, 2013) | the five reports above | abstracts |
| 33 | ground-truth | PRImA dataset: contemporary pages, emphasis on magazines, technical articles and colour originals; detailed page and region ground truth; semi-automated tool; PAGE format | Antonacopoulos, Bridson, Papadopoulos & Pletschacher, ICDAR 2009 pp. 296–300, https://doi.org/10.1109/ICDAR.2009.271 (author PDF ICDAR2009_Antonacopoulos_Dataset.pdf) | abstract; §2 |
| 34 | ground-truth | 1,240 ground-truthed images at the time of writing | same | §2, p. 2 |
| 35 | ground-truth | PAGE: XML framework recording image characteristics (borders, distortions, binarisation), layout structure and content; used in public datasets and the ICDAR competition series | Pletschacher & Antonacopoulos, ICPR 2010 pp. 257–260, https://doi.org/10.1109/ICPR.2010.72 | abstract |
| 36 | datasets, detection | PubLayNet (Aug 2019): >1M PubMed Central articles matched; over 360 thousand images; classes text, title, list, table, figure; test macro-average mAP 0.900 (Faster R-CNN), 0.907 (Mask R-CNN) | Zhong, Tang & Jimeno Yepes, arXiv:1908.07836v1, https://arxiv.org/abs/1908.07836 | abstract; Table I p. 2; Table III p. 5 |
| 37 | datasets | DocBank (Jun 2020): 500K pages, 12 types, token-level labels, weak supervision from LaTeX on arXiv | Li et al., arXiv:2006.01038v3 | abstract; p. 4 |
| 38 | datasets | DocLayNet (Jun 2022): 80,863 pages; 11 classes; human annotation; 7,059 double- and 1,591 triple-annotated; six categories (financial reports, manuals, scientific articles, laws & regulations, patents, government tenders) | Pfitzmann et al., arXiv:2206.01062v1, https://arxiv.org/abs/2206.01062 | abstract; §3 pp. 2–3 |
| 39 | datasets | Sets from scientific repositories lack layout variability; accuracy drops on diverse layouts; DocLayNet-trained models more robust | same | abstract |
| 40 | detection | DocLayNet test mAP@0.5–0.95: Mask R-CNN R50 72.4, Mask R-CNN R101 73.5, Faster R-CNN R101 73.4, YOLOv5x6 76.8, human 82–83; COCO 2017 pre-training | same | Table 2 and caption, p. 6 |
| 41 | detection, open | Detectors are 6–10% below human pairwise agreement; YOLOv5 beats humans on Text, Table, Picture; detectors are easiest to use (COCO format, detectron2); PubLayNet/DocBank baselines used Mask/Faster R-CNN | same | §5, p. 6 |
| 42 | detection | YOLO: Redmon, Divvala, Girshick & Farhadi, arXiv:1506.02640, June 2015 | https://arxiv.org/abs/1506.02640 | arXiv API record |
| 43 | detection | Mask R-CNN: He, Gkioxari, Dollár & Girshick, arXiv:1703.06870, March 2017 | https://arxiv.org/abs/1703.06870 | arXiv API record |
| 44 | detection | DocLayout-YOLO (Oct 2024): pre-trains on synthetic DocSynth-300K built with a Mesh-candidate BestFit (2-D bin packing) algorithm | Zhao, Kang, Wang & He, arXiv:2410.12628v1 | abstract |
| 45 | pixels | FCN: Long, Shelhamer & Darrell, arXiv:1411.4038, Nov 2014 | https://arxiv.org/abs/1411.4038 | arXiv API record |
| 46 | pixels | U-Net: Ronneberger, Fischer & Brox, arXiv:1505.04597, May 2015; contracting and expanding path | https://arxiv.org/abs/1505.04597 ; described in dhSegment §II | arXiv API record; dhSegment p. 1 |
| 47 | pixels | dhSegment (2018, ICFHR pp. 7–12): one pixel-wise CNN plus task post-processing for page extraction, baselines, layout, illustrations; ResNet-50 contracting path | Oliveira, Seguin & Kaplan, arXiv:1804.10371v2; https://doi.org/10.1109/ICFHR-2018.2018.00011 | abstract; §III-B p. 3 |
| 48 | pixels | ARU-Net (2018; IJDAR 2019): U-Net extended with residual blocks and spatial attention; classes baseline/separator/other; <50 training images; cBAD 2017 complex track F 0.859 → 0.922 | Grüning, Leifert, Strauß, Michael & Labahn, arXiv:1802.03345v2 | abstract; §1 p. 2 |
| 49 | historical | READ-BAD (May 2017): 2,036 archival images; baseline evaluation without binarisation, handles skewed and rotated lines; used by cBAD 2017 | Grüning et al., arXiv:1705.03311v2, https://arxiv.org/abs/1705.03311 | abstract |
| 50 | historical | cBAD 2017: Diem, Kleber, Fiel, Grüning & Gatos, ICDAR 2017, pp. 1355–1360 | https://doi.org/10.1109/ICDAR.2017.222 | Crossref record |
| 51 | historical | cBAD 2019: baseline detection is simplified text-line extraction; larger, more diverse dataset; performance increased substantially since 2017 | Diem, Kleber, Sablatnig & Gatos, ICDAR 2019 pp. 1494–1498, https://doi.org/10.1109/ICDAR.2019.00240 | abstract (via Semantic Scholar) |
| 52 | pretraining | LayoutLM (Dec 2019): joint text and layout pre-training; IIT-CDIP Test Collection, >6M documents, 11M scanned images | Xu et al., arXiv:1912.13318v5 | abstract; §3 p. 4 |
| 53 | pretraining | LayoutLMv2 (Dec 2020): text, layout and image; text-image alignment and matching tasks; spatial-aware self-attention | Xu et al., arXiv:2012.14740v4, https://arxiv.org/abs/2012.14740 | abstract |
| 54 | pretraining | LayoutLMv3 (Apr 2022): unified text and image masking; 95.1 mAP@[0.50:0.95] on PubLayNet validation | Huang et al., arXiv:2204.08387v3, https://arxiv.org/abs/2204.08387 | abstract; Table 2, p. 7 |
| 55 | pretraining | DiT (Mar 2022): self-supervised document image transformer; 42M IIT-CDIP images; DiT-L (Cascade) 0.949 overall mAP on PubLayNet validation | Li et al., arXiv:2203.02378v3, https://arxiv.org/abs/2203.02378 | abstract; §3 p. 5; Table 2 p. 6 |
| 56 | parsers | MinerU (Sep 2024): open-source; PDF-Extract-Kit models plus pre- and post-processing rules | Wang et al., arXiv:2409.18839v1, https://arxiv.org/abs/2409.18839 | abstract |
| 57 | parsers | MinerU: layout detection, task-specific models per region, Markdown output with a reading-order algorithm | OmniDocBench, arXiv:2412.07626v2 | §2 Related work, p. 3 |
| 58 | parsers | MinerU2.5 (Sep 2025): 1.2B-parameter VLM; layout on downsampled image, recognition on native-resolution crops | Niu et al., arXiv:2509.22186v2, https://arxiv.org/abs/2509.22186 | abstract |
| 59 | parsers | PaddleOCR-VL (Oct 2025): PP-DocLayoutV2 (extends RT-DETR) localises regions and predicts reading order; PaddleOCR-VL-0.9B (NaViT-style encoder + ERNIE-4.5-0.3B) recognises text, tables, formulas, charts; post-processing writes Markdown and JSON; 109 languages | Cui et al., arXiv:2510.14528v4, https://arxiv.org/abs/2510.14528 | abstract; §2.1 pp. 4–7 |
| 60 | omnidocbench | OmniDocBench (Dec 2024): nine document sources incl. handwritten notes and newspapers; 19 layout categories; 15 attribute labels; pipelines and VLMs; end-to-end and task-specific (incl. layout detection) evaluation | Ouyang et al., arXiv:2412.07626v2, https://arxiv.org/abs/2412.07626 | abstract; §1 |
| 61 | omnidocbench | v1.0 has 981 pages | same; also PaddleOCR-VL §4 | §3 p. 4 |
| 62 | omnidocbench | v1.5 adds 374 documents for 1,355 pages; formulas scored with CDM; overall = weighted text, formula and table metrics | PaddleOCR-VL, arXiv:2510.14528v4 | §4, p. 11 |
| 63 | omnidocbench | PaddleOCR-VL overall 92.86 on OmniDocBench v1.5 (reported) | same | §4 and Table 2, p. 11 |
| 64 | omnidocbench | MinerU2.5 overall 90.67 on OmniDocBench (1,355 pages) (reported); same value listed in PaddleOCR-VL Table 2 | MinerU2.5, arXiv:2509.22186v2 | p. 11; Table 5 and text p. 21 |
| 65 | open | Reading order is not always a sequence; complex layouts need ordered/unordered groups | Clausner, Pletschacher & Antonacopoulos, ICDAR 2013 pp. 688–692, https://doi.org/10.1109/ICDAR.2013.141 (author PDF ICDAR2013_Clausner_ReadingOrder.pdf) | abstract; §I p. 1 |
| 66 | open | ReadingBank (Aug 2021): 500,000 document images with reading order, built from Word XML | Wang et al., LayoutReader, arXiv:2108.11591v2, https://arxiv.org/abs/2108.11591 | abstract |
| 67 | open | IMPACT dataset: about 700,000 page images from 15 content holders; 17th to early 20th century; 25 languages; 11 scripts | HNLA 2013, https://doi.org/10.1109/ICDAR.2013.293 | §II, p. 2 |
| 68 | open | RoDLA (Mar 2024): first robustness benchmark for DLA (authors' claim); 450K images from three datasets; 36 perturbations | Chen et al., arXiv:2403.14442v1, https://arxiv.org/abs/2403.14442 | abstract |

## Images

Every image in the deck, with its origin and licence. Paper figures are used only where the arXiv
licence allows reuse with attribution (checked on each paper's arXiv abstract page on 2026-11-28);
papers under the arXiv non-exclusive licence get no figures. Each slide repeats its credit in the footer.

| # | Slide | Image | Origin | Licence |
| --- | --- | --- | --- | --- |
| I1 | rule-demo, bottom-up, doclaynet-pages | DocLayNet v1.1 test pages (rows 1504, 101, 2510, 2512, 3500, 4000) and their bounding-box labels | https://huggingface.co/datasets/docling-project/DocLayNet-v1.1 (README "Licensing Information") | CDLA-Permissive-1.0 |
| I2 | rule-demo | RLSA and recursive X-Y cut panels: our own run of textbook versions (hand-set thresholds) on the scientific-article page of I1; an illustration, not a reported result | this deck | as I1 |
| I3 | bottom-up | Nearest-neighbour links between connected components (Docstrum idea): our own illustration on the page of I1 | this deck | as I1 |
| I4 | doclaynet-pages | Six pages with the dataset's boxes redrawn in the deck's colours; class names from the dataset README | I1 | as I1 |
| I5 | dhsegment-fig | Fig. 1 (system overview) and Fig. 2 (network architecture), cropped from the PDF | Oliveira, Seguin & Kaplan, arXiv:1804.10371v2, pp. 2–3 | CC BY-SA 4.0 |
| I6 | pretrain-figs | Fig. 3 (architecture and pre-training objectives), cropped | Huang et al., LayoutLMv3, arXiv:2204.08387v3, p. 3 | CC BY-NC-SA 4.0 |
| I7 | pretrain-figs | Fig. 2 (model architecture of DiT with MIM pre-training), cropped | Li et al., DiT, arXiv:2203.02378v3, p. 3 | CC BY-NC-SA 4.0 |
| I8 | paddle-fig | Fig. 2 (overview of PaddleOCR-VL), cropped | Cui et al., PaddleOCR-VL, arXiv:2510.14528v4, p. 5 | CC BY 4.0 |

Facts stated in the image captions: dhSegment's ResNet-50 contracting path (row 47), LayoutLMv3's
text and image inputs with 1-D and 2-D positions and its three pre-training heads (I6 figure and row 54),
DiT's dVAE tokenizer and masked image modelling (I7 figure and row 55), PaddleOCR-VL's two stages and
Markdown/JSON output (row 59), DocLayNet's 11 classes and six categories (row 38).
