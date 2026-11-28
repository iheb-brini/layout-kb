# Outline: A short history of document layout analysis

23 slides, about 30 minutes. Each entry gives the slide’s point, the text and images on the slide and the speaker notes (the same notes are in the deck).
Sources for every fact are in [sources.md](sources.md); each row there names the slide it supports, and the image list is at its end.

## What layout analysis is and how the story runs.

### 1. From cutting white gaps to reading the page (`cover`)

**Point.** Title: the task, the time span (1982–2025) and the promise that every fact is sourced.

**On the slide:**

- Document layout analysis · 1982–2025
- How methods for finding regions on a page, naming them and ordering them changed, from hand-written rules to vision-language parsers.

**Speaker notes.** Welcome. This talk follows one task through about forty years: given an image of a page, find its regions, say what each one is, and say in what order a person would read them. Every date, name and number on these slides comes from the primary paper, its DOI record or its arXiv page; the full list is in sources.md next to this deck. The drawing on the right is one of the oldest ideas in the talk: cut the page along its white gaps.

### 2. Two questions about every page (`what-is`)

**Point.** Define the two questions: physical layout (where) and logical layout (what, and in what order).

**On the slide:**

- The task
- Physical layout
- Where are the regions? Boxes or polygons around blocks of text, figures, tables and lines.
- Logical layout
- What is each region (title, body text, figure, caption), and in what order is it read? The rust line is the reading order.
- Haralick (1994) lists the steps of page understanding: find the geometric layout, label blocks as text or non-text, find the reading order, run OCR, then find the logical layout.
- Haralick, “Document image understanding: geometric and logical layout”, CVPR 1994, abstract

**Speaker notes.** Layout analysis answers two questions. Physical, or geometric, layout: where the regions are. Logical layout: what each region is and in what order a reader goes through them. Haralick’s 1994 survey lists these as separate steps of page understanding, and the PRImA dataset from 2009 is still described as a dataset for physical and logical layout analysis. Keep the two questions in mind: by the end of the talk, a parser such as PaddleOCR-VL predicts regions and their reading order in a single layout step.

### 3. Five overlapping stages (`eras`)

**Point.** Give the whole arc in five overlapping stages before going into each.

**On the slide:**

- The arc
- 1982–2009
- Rules
- Smearing, X-Y cuts, Docstrum, Voronoi regions, whitespace, tab-stops.
- 2003–2019
- Shared tests
- ICDAR competitions, the PRImA dataset, PAGE XML, baseline contests.
- 2018–2024
- Learned models
- Pixel labelling, object detectors, datasets of 80,000 to 500,000 pages.
- 2019–2022
- Pre-training
- LayoutLM family and DiT, trained first on millions of unlabelled pages.
- 2024–2025
- Page parsers
- MinerU, PaddleOCR-VL: layout as the first stage of a full parse.
- Dates are the first and last examples in this talk, not hard borders: rules, tests and learned models ran side by side for years.
- Each date is sourced on its own slide; full list in sources.md

**Speaker notes.** Here is the whole story on one slide. The stages overlap: the ICDAR competitions started while rule-based methods were still the norm, and baseline contests for historical pages ran into the deep-learning years. The dates are simply the first and last examples I use. The “80,000 to 500,000 pages” are DocLayNet (80,863 pages) and DocBank (500K pages); PubLayNet sits in between with over 360,000 images.

## Rule-based methods, 1982 to 2009.

### 4. Cut the page along its white gaps (`top-down`)

**Point.** Top-down rules: RLSA smearing and the recursive X-Y cut.

**On the slide:**

- Rule-based · top-down
- 1982 · Wong, Casey & Wahl
- Run-length smoothing (RLSA)
- Fill each white run between black pixels that is shorter than a threshold. Nearby characters merge into solid blocks, which a classifier then labels as text or image.
- 1984 · Nagy & Seth · 1995 · Ha, Haralick & Phillips
- Recursive X-Y cut
- Use projection profiles to cut the page into blocks, then cut each block again. The result is a tree of rectangles. Ha et al. run the cuts on the boxes of connected components instead of on pixels, which is much faster.
- Wong, Casey & Wahl, IBM J. Res. Dev. 26(6), 1982 · Nagy & Seth 1984 · Ha, Haralick & Phillips, ICDAR 1995 · descriptions also from DocBank §7.1 and LayoutLM §2

**Speaker notes.** The first family works from the whole page down. RLSA, the run-length smoothing algorithm, appears in the 1982 Document Analysis System paper by Wong, Casey and Wahl at IBM: short white gaps are filled so that characters smear into blocks, and the blocks are classified as text or not. A companion paper by Wahl, Wong and Casey, also 1982, is the one DocBank credits with introducing the rule. The X-Y cut is credited to Nagy and Seth, 1984: it uses projection profiles, the count of black pixels per row and per column, to decide where to cut, and repeats inside each piece. Ha, Haralick and Phillips showed in 1995 that running it on connected-component boxes instead of pixels gives a large speed-up. In their words, the X-Y cut decomposes the page into a set of rectangular blocks.

### 5. What smearing and cutting do to a page (`rule-demo`)

**Point.** Show both top-down rules on a real page (our own illustration).

**On the slide:**

- Rule-based · on a real page
- Input page
- RLSA: short white runs filled, text merges into blocks
- X-Y cut: dashed lines are cuts at white gaps
- Our own run of basic RLSA and X-Y cut, hand-set thresholds · page: DocLayNet v1.1 test set, CDLA-Permissive-1.0
- [image] A scanned scientific article page with two plots at the top and paragraphs of text and equations below
- [image] The same page after run-length smoothing: text lines and paragraphs have merged into solid blue blocks
- [image] The same page split by recursive X-Y cuts: dashed rust cut lines at white gaps and blue boxes around each resulting block

**Speaker notes.** An illustration, not a result from a paper: a few lines of code running textbook versions of both methods on one DocLayNet test page.

### 6. Grow regions from the characters up (`bottom-up`)

**Point.** Bottom-up rules: Docstrum clustering and area Voronoi segmentation, with a nearest-neighbour illustration.

**On the slide:**

- Rule-based · bottom-up
- 1993 · O’Gorman · IEEE TPAMI
- Docstrum
- Cluster connected components with their nearest neighbours. This measures skew and line spacing, gives lines and blocks, and works at any skew angle.
- 1997–1998 · Kise, Sato et al. · CVIU
- Area Voronoi diagram
- Build the area Voronoi diagram of the page, then segment it by selecting which Voronoi edges are borders between regions.
- Nearest-neighbour links between characters: blue = along the line, rust = between lines. Our own illustration of the Docstrum idea.
- O’Gorman, IEEE TPAMI 15(11), 1993, abstract · Kise, Sato & Matsumoto, DIA 1997 · Kise, Sato & Iwata, CVIU 70(3), 1998 · page: DocLayNet v1.1, CDLA-Permissive-1.0
- [image] Four lines of text with a dot on each character; blue links join each character to its neighbours along the line, a few rust links run between lines

**Speaker notes.** The second family starts from the smallest pieces, the connected components, and groups them. O’Gorman’s document spectrum, or Docstrum, from 1993 clusters each component with its nearest neighbours; the abstract stresses that it is independent of skew angle and of text spacing, and can handle regions with different orientations on one page. The strip shows the idea on a real page: links along a line are short and nearly horizontal, links between lines are longer and nearly vertical. Kise and colleagues built on the area Voronoi diagram; their 1997 workshop paper frames segmentation as the selection of Voronoi edges, and the journal paper appeared in CVIU in June 1998.

### 7. Model the white space, then the column grid (`background`)

**Point.** Later rule-based work: whitespace geometry (Breuel) and the hybrid tab-stop method (Smith, Tesseract).

**On the slide:**

- Rule-based · geometry and hybrids
- 2002–2003 · Breuel · DAS, ICDAR
- Whitespace rectangles
- Treat layout as geometry: search for the maximal empty rectangles on the page, at any orientation, and use them as the page’s background structure. Breuel reports these geometric algorithms as robust to noise and usable for many languages and layouts.
- 2009 · Smith · ICDAR · Tesseract
- Tab-stop detection
- A hybrid: work bottom-up to find text, find the tab-stops the typesetter used, infer the columns from them, then apply the columns top-down to impose structure and reading order. The code ships in the Tesseract OCR engine.
- Breuel, DAS 2002, LNCS pp. 188–199 · Breuel, ICDAR 2003 pp. 66–70 · Breuel 2003, “High performance document layout analysis” · Smith, ICDAR 2009 pp. 241–245, abstract

**Speaker notes.** Two later lines of rule-based work. Thomas Breuel’s papers from 2002 and 2003 treat layout as a geometry problem; the 2003 ICDAR paper is an algorithm for finding maximal whitespace rectangles at arbitrary orientations. His 2003 summary paper says the resulting systems are robust to noise and spurious features and apply to many languages and layouts. Ray Smith’s 2009 tab-stop method is explicitly hybrid: bottom-up to form a first guess and find tab-stops, then top-down using the column layout, which also gives a reading order. The paper says the full C++ source is part of the Tesseract open-source OCR engine. Smith also entered it in the ICDAR 2009 page segmentation competition, which comes up in two slides.

### 8. Rules worked on the pages they were written for. (`rules-limit`)

**Point.** Statement slide: why the field moved on from hand-written rules.

**On the slide:**

- The limit of rules
- Later authors sum up the rule-based era the same way: the rules took a lot of human effort to tune, and they often failed on documents from other sources or with complex layouts.
- LayoutLM, arXiv:1912.13318, §2 Related work · DocBank, arXiv:2006.01038, §7.1 · ICDAR 2009 Page Segmentation Competition, §1

**Speaker notes.** This is the turning point. Two of the papers from the deep-learning era make the same diagnosis of the rule-based methods: they needed extensive human effort to find good rules, and they did not generalise to documents from other sources; DocBank adds that they struggle with complex documents. The organisers of the ICDAR 2009 competition said something similar from the evaluation side: successful methods were often devised for one application and fine-tuned to their authors’ own images. That is the gap the competitions on the next slide tried to close.

## Shared tests and ground truth, 2003 to 2019.

### 9. The ICDAR page segmentation competitions (`competitions`)

**Point.** The ICDAR page segmentation competitions gave everyone the same test, 2003–2013.

**On the slide:**

- Evaluation · 2003–2013
- Year | Pages | Evaluation set | Methods submitted
- 2003 | Contemporary, scanned | 32 pages: 25% technical, 75% magazine | 3
- 2005 | Contemporary, scanned | 26 pages: 30% technical, 70% magazine | 4
- 2007 | Contemporary, scanned | 32 pages: 47% technical, 53% magazine | 3
- 2009 | Contemporary, from the PRImA dataset | New metrics that check reading order | 4, plus FineReader 8.1 and OCRopus 0.3.1
- 2011 | Historical (IMPACT project) | 100 images | 4, plus one commercial system
- 2013 | Historical newspapers (IMPACT) | 50 newspaper images | 5, plus one commercial and one open-source
- Each report ends on the same note: methods were maturing, but robust methods for everyday or historical pages were still needed.
- Antonacopoulos et al., ICDAR 2003, 2005, 2007, 2009, 2011, 2013 competition reports (author PDFs, primaresearch.org), §2–§5

**Speaker notes.** From 2003 the community had a shared test. Antonacopoulos and colleagues ran a page segmentation competition at every ICDAR: authors got a small evaluation set and returned their results, later their executables. The early sets were small, around 30 scanned pages mixing technical articles and magazines. In 2009 the series moved to the new PRImA dataset and a new evaluation scheme that, for example, penalises a merge or split only if it breaks the reading order; it also ran ABBYY FineReader Engine 8.1 and OCRopus 0.3.1 for comparison, and Ray Smith submitted his Tesseract tab-stop method. From 2011 the focus turned to historical material from the IMPACT project. The 2003 to 2009 abstracts all conclude that there is still a considerable need for robust methods for everyday documents; the 2011 and 2013 abstracts say the same for the idiosyncrasies of historical documents and newspapers.

### 10. A shared dataset and a shared file format (`ground-truth`)

**Point.** The PRImA dataset and the PAGE XML format made ground truth shareable.

**On the slide:**

- Evaluation · ground truth
- 2009 · Antonacopoulos et al. · ICDAR
- PRImA layout analysis dataset
- Realistic contemporary pages, with emphasis on magazines, technical articles and colour originals, and detailed ground truth per page and per region. It held 1,240 ground-truthed images when published, made with a semi-automated tool.
- 2010 · Pletschacher & Antonacopoulos · ICPR
- PAGE XML format
- One XML representation for each stage of the pipeline: image properties (borders, distortions, binarisation), layout structure and page content. It was used in public contemporary and historical datasets and in the ICDAR competitions.
- Antonacopoulos, Bridson, Papadopoulos & Pletschacher, ICDAR 2009 pp. 296–300, abstract and §2 · Pletschacher & Antonacopoulos, ICPR 2010 pp. 257–260, abstract

**Speaker notes.** Competitions need ground truth that others can reuse. The PRImA layout analysis dataset, presented at ICDAR 2009, was built for realistic pages with complex layouts; at publication it had 1,240 ground-truthed images, with magazines and technical articles. Its ground truth is stored in PAGE, the Page Analysis and Ground-truth Elements format, published at ICPR 2010. PAGE records not just regions but also image properties such as borders, geometric distortions and binarisation, so that each stage of a pipeline, not only the final text, can be evaluated. The PRImA site still describes the dataset as being for physical and logical layout analysis.

### 11. For archives, evaluate baselines, not pixels (`historical`)

**Point.** For archives, baselines replaced pixel ground truth: READ-BAD and cBAD.

**On the slide:**

- Evaluation · historical pages
- 2,036
- archival page images in READ-BAD (2017), from different places and periods, with varied layouts and degradation.
- Each text line is represented by its baseline. Scoring baselines needs no binarised, pixel-level ground truth, and it handles skewed and rotated lines.
- cBAD 2017 used this scheme at ICDAR 2017. cBAD 2019 followed with a larger, more diverse dataset, and reports that baseline detection improved substantially since 2017.
- Grüning et al., READ-BAD, arXiv:1705.03311, abstract · Diem et al., cBAD, ICDAR 2017 pp. 1355–1360 · Diem et al., cBAD, ICDAR 2019 pp. 1494–1498, abstract

**Speaker notes.** Historical and handwritten pages raised a different problem. The usual text-line scores, detection rate and recognition accuracy, need binarised ground truth annotated at pixel level, which READ-BAD’s authors call laborious and not needed to judge a method. The READ-BAD dataset from 2017 collected 2,036 archival images and proposed scoring text lines by their baselines, which needs no binarisation and copes with skewed and rotated lines. That scheme was used by the cBAD competition at ICDAR 2017, organised by Diem, Kleber, Fiel, Grüning and Gatos, and by a 2017 competition on medieval manuscripts. The 2019 edition calls baseline detection a simplified text-line extraction, used before text recognition, and says performance increased substantially since 2017.

## Learned models and large datasets, 2014 to 2024.

### 12. Label every pixel, then group the pixels (`pixels`)

**Point.** First deep-learning wave: pixel labelling (FCN, U-Net, dhSegment, ARU-Net).

**On the slide:**

- Deep learning · pixel labelling
- 2014–2015 · from general computer vision
- FCN and U-Net
- Fully convolutional networks (Long, Shelhamer & Darrell) and U-Net (Ronneberger, Fischer & Brox) predict a class for every pixel. U-Net pairs a contracting path with an expanding one.
- 2018 · Oliveira, Seguin & Kaplan · ICFHR
- dhSegment
- One pixel-wise CNN with a ResNet-50 encoder, plus small task-specific post-processing, for page extraction, baselines, layout and illustrations in historical documents.
- 2018 · Grüning et al. · IJDAR 2019
- ARU-Net
- A U-Net with residual blocks and attention labels pixels as baseline, separator or other; clustering then builds the lines. Trained with fewer than 50 annotated images; raised the cBAD 2017 complex-track F-value from 0.859 to 0.922.
- arXiv:1411.4038 · arXiv:1505.04597 · dhSegment, arXiv:1804.10371, abstract and §III-B · ARU-Net, arXiv:1802.03345, abstract and §1

**Speaker notes.** The first deep-learning wave treated a page like a segmentation map. Fully convolutional networks, from late 2014, and U-Net, from 2015, were built for natural and biomedical images; both predict a label for every pixel. dhSegment, from 2018, argues that historical documents need one generic approach rather than a hand-tuned method per task: a single pixel-wise CNN, whose contracting path is a ResNet-50 and whose expanding path returns to full resolution, plus a few simple post-processing steps, covers pages, baselines, layout and illustrations. ARU-Net extends U-Net with residual blocks and spatial attention; it labels pixels as baseline, separator or other, clusters them into baselines, and can be trained from scratch on fewer than 50 annotated images thanks to data augmentation. On the complex track of cBAD 2017 it raised the F-value from 0.859 to 0.922.

### 13. One network, several historical-document tasks (`dhsegment-fig`)

**Point.** Show dhSegment’s own figures: one network, several tasks.

**On the slide:**

- Deep learning · inside dhSegment
- Overview: the same network, then a small post-processing step per task (page, baselines, boxes).
- Network: ResNet-50 contracting path (yellow blocks) and an expanding path back to full resolution.
- Figures 1 and 2 from Oliveira, Seguin & Kaplan, “dhSegment”, arXiv:1804.10371, licensed CC BY-SA 4.0
- [image] dhSegment overview: three historical page images go through the same segmentation network, producing probability maps that page, line and box post-processing turn into a page outline, baselines and an ornament box
- [image] dhSegment network diagram: a ResNet-50 contracting path going down in resolution and an expanding path going back up, joined by skip connections

**Speaker notes.** The two figures from the dhSegment paper: one pixel-wise network shared by all tasks, and its U-shaped architecture.

### 14. Treat each region as an object to detect (`detection`)

**Point.** Second wave: regions as objects for detectors; DocLayNet numbers against human agreement.

**On the slide:**

- Deep learning · object detection
- Detectors from general computer vision, such as YOLO (2015) and Mask R-CNN (2017), put a labelled box around each region.
- On PubLayNet’s test set, Mask R-CNN reached 0.907 mAP, averaged over its five classes.
- DocLayout-YOLO (2024) pre-trains a YOLO detector on DocSynth-300K, a set of synthetic pages.
- DocLayNet test set, mAP@0.5–0.95
- Models pre-trained on COCO 2017; humans = agreement between annotators
- Mask R-CNN R50
- 72.4
- Faster R-CNN R101
- 73.4
- Mask R-CNN R101
- 73.5
- YOLOv5x6
- 76.8
- Human agreement
- 82–83
- Bars start at 0 mAP.
- YOLO, arXiv:1506.02640 · Mask R-CNN, arXiv:1703.06870 · PubLayNet, arXiv:1908.07836, Table III · DocLayNet, arXiv:2206.01062, Table 2 · DocLayout-YOLO, arXiv:2410.12628, abstract

**Speaker notes.** The second deep-learning approach treats each region as an object. DocLayNet’s authors call object detectors the easiest models to use, thanks to COCO-format ground truth and frameworks such as detectron2, and note that the PubLayNet and DocBank baselines also used Mask R-CNN and Faster R-CNN. On PubLayNet’s test set Mask R-CNN reached a macro-average mAP of 0.907 over text, title, list, table and figure, and Faster R-CNN 0.900. The chart is DocLayNet’s Table 2: on its harder, more varied pages, the detectors sit between 72.4 and 76.8 mAP, while pairs of human annotators agree at 82 to 83. The authors note YOLOv5 even beats humans on some labels, such as Text, Table and Picture. In 2024 DocLayout-YOLO added pre-training on 300,000 synthetic pages, generated by treating page synthesis as a two-dimensional bin-packing problem.

### 15. Large datasets made training possible (`datasets`)

**Point.** PubLayNet, DocBank and DocLayNet: how size and labelling changed, and why variety matters.

**On the slide:**

- Deep learning · data
- Dataset | Size | Classes | How it was labelled | Source documents
- PubLayNet 2019 | over 360,000 images | 5 | Automatic: PDF matched to its XML | PubMed Central articles
- DocBank 2020 | 500,000 pages | 12 | Weak supervision from LaTeX source, per token | arXiv papers
- DocLayNet 2022 | 80,863 pages | 11 | By people; 7,059 pages twice and 1,591 three times | Financial reports, manuals, science, law, patents, tenders
- DocLayNet’s authors found that sets drawn only from scientific articles lack layout variety, and that models trained on them lose accuracy on more diverse pages.
- PubLayNet, arXiv:1908.07836, abstract, Table I · DocBank, arXiv:2006.01038, abstract, p. 4 · DocLayNet, arXiv:2206.01062, abstract, §3 pp. 2–3

**Speaker notes.** Detectors need data, and three datasets set the pace. PubLayNet, from 2019, matched the XML and PDF of over a million PubMed Central articles to label over 360,000 page images with five classes: text, title, list, table and figure. DocBank, from 2020, used weak supervision from LaTeX sources on arXiv to label 500,000 pages at token level with 12 types. Both are automatic, and both come from scientific papers. DocLayNet, from 2022, went the other way: 80,863 pages labelled by people, from six document categories, with a share of pages labelled two or three times to measure agreement. Its abstract says models trained on the scientific-only sets lose accuracy on more varied layouts, and that DocLayNet-trained models are more robust.

### 16. DocLayNet: six kinds of documents, boxed by people (`doclaynet-pages`)

**Point.** Show what DocLayNet looks like: one labelled page per document category.

**On the slide:**

- Deep learning · data
- Financial report
- Scientific article
- Law
- Government tender
- Manual
- Patent
- Text
- Title, section header
- Table
- Picture
- List item
- Caption
- Formula
- Page header, footer, footnote
- One test page per document category. The coloured boxes are the dataset’s own human labels; DocLayNet uses 11 classes, grouped here into 8 colours.
- Pages and labels: DocLayNet v1.1 test set (docling-project/DocLayNet-v1.1), CDLA-Permissive-1.0 · boxes redrawn by us from its labels
- [image] Financial report page with section headers, text and four tables boxed
- [image] Scientific article page with two plots, a caption, text paragraphs and formulas boxed
- [image] Chinese law page with a title, section headers, a list and text boxed
- [image] Tender specification page with a logo, a table, section headers and text boxed
- [image] Software manual page with section headers, list items, a table and text boxed
- [image] Chinese patent front page with a title, a figure, list items, a table and text boxed

**Speaker notes.** One test page from each of DocLayNet’s six document categories, with the human-drawn boxes from the dataset redrawn in this deck’s colours.

## Pre-training and page parsers, 2019 to 2025.

### 17. Pre-train on millions of pages, then fine-tune (`pretraining`)

**Point.** Pre-trained document models: LayoutLM v1–v3 and DiT, with their PubLayNet scores.

**On the slide:**

- Pre-trained document models · 2019–2022
- Dec 2019 · Xu et al.
- LayoutLM
- Learns text and 2-D position together. Pre-trained on the IIT-CDIP collection: 11 million scanned images.
- Dec 2020 · Xu et al.
- LayoutLMv2
- Adds the page image, new text–image pre-training tasks and spatial-aware self-attention.
- Apr 2022 · Huang et al.
- LayoutLMv3
- One masking objective for text and image patches. 95.1 mAP on PubLayNet validation.
- Mar 2022 · Li et al.
- DiT
- Image only, self-supervised on 42 million IIT-CDIP pages. 94.9 mAP on PubLayNet validation (DiT-L, Cascade R-CNN).
- arXiv:1912.13318 §3 · arXiv:2012.14740 abstract · arXiv:2204.08387 Table 2 · arXiv:2203.02378 §3, Table 2 · mAP@[0.50:0.95]

**Speaker notes.** From 2019 the recipe changed again: first pre-train a large model on millions of unlabelled pages, then fine-tune it for layout or other tasks. LayoutLM, from December 2019, models text together with each word’s 2-D position; its authors say this was the first time text and layout were learned jointly for document-level pre-training. It was pre-trained on the IIT-CDIP Test Collection, over 6 million documents and 11 million scanned images. LayoutLMv2 added the image and spatial-aware attention; LayoutLMv3 unified the masking of text and image patches and reports 95.1 mAP on the PubLayNet validation set. DiT goes image-only: a self-supervised document image transformer trained on 42 million IIT-CDIP pages, reporting 94.9 mAP on PubLayNet validation with the large model and a Cascade R-CNN head. All these scores are on PubLayNet, the scientific-article set from two slides back.

### 18. Text, layout and image in one Transformer (`pretrain-figs`)

**Point.** Show the LayoutLMv3 and DiT architecture figures side by side.

**On the slide:**

- Pre-trained document models · architectures
- LayoutLMv3: words and image patches, each with 1-D and 2-D positions, in one Transformer; three pre-training heads.
- DiT: image patches only; a dVAE tokenizer gives targets for masked image modelling.
- Fig. 3 of Huang et al., LayoutLMv3, arXiv:2204.08387 · Fig. 2 of Li et al., DiT, arXiv:2203.02378 · both licensed CC BY-NC-SA 4.0
- [image] LayoutLMv3 architecture: word embeddings and image patch embeddings, each with 1-D and 2-D position embeddings, enter one multimodal Transformer trained with masked language, masked image and word-patch alignment heads
- [image] DiT architecture: a dVAE tokenizer turns document images into visual tokens; the DiT encoder sees masked image patches and predicts the tokens with a masked image modelling head

**Speaker notes.** The architecture figures of LayoutLMv3 and DiT, side by side: one multimodal, one image-only.

### 19. Layout becomes stage one of a page parser (`parsers`)

**Point.** Today layout is stage one of a page parser: MinerU, MinerU2.5, PaddleOCR-VL.

**On the slide:**

- Today · 2024–2025
- 1 · Layout
- Find the regions, their classes and their reading order.
- 2 · Recognition
- Read each region with a model for its content: text, tables, formulas, charts.
- 3 · Assembly
- Join the results in reading order and write Markdown or JSON.
- Sep 2024 · MinerU
- Open-source pipeline: PDF-Extract-Kit models plus pre- and post-processing rules.
- Sep 2025 · MinerU2.5
- One 1.2B-parameter vision-language model: layout on a downsampled page, then recognition on native-resolution crops.
- Oct 2025 · PaddleOCR-VL
- PP-DocLayoutV2 finds regions and reading order; a 0.9B VLM (NaViT-style encoder, ERNIE-4.5-0.3B) reads them. 109 languages.
- MinerU, arXiv:2409.18839, abstract · MinerU2.5, arXiv:2509.22186, abstract · PaddleOCR-VL, arXiv:2510.14528, abstract and §2.1 · OmniDocBench, arXiv:2412.07626, §2

**Speaker notes.** Today layout analysis is rarely the end product. The newer systems parse a whole page, and layout is their first stage. MinerU, released in 2024, is a pipeline of PDF-Extract-Kit models with fine-tuned pre- and post-processing rules; the OmniDocBench paper describes it as layout detection first, then task-specific models per region, then Markdown output ordered by a reading-order algorithm. MinerU2.5, from September 2025, replaces most of that with one 1.2-billion-parameter vision-language model, but keeps a two-stage, coarse-to-fine design: global layout on a downsampled image, then content recognition on native-resolution crops, to avoid the cost of processing high-resolution input. PaddleOCR-VL, from October 2025, has the same split: PP-DocLayoutV2, a detector extending RT-DETR, finds the regions and predicts reading order; a compact 0.9B VLM then recognises each element, in 109 languages, and a light post-processing step writes Markdown and JSON. The old question, where the regions are and in what order, is still asked explicitly inside these models.

### 20. Layout first, then a small VLM reads each region (`paddle-fig`)

**Point.** Show PaddleOCR-VL’s overview figure: layout stage, then a small VLM.

**On the slide:**

- Today · inside PaddleOCR-VL
- PP-DocLayoutV2 finds regions, classes and reading order; PaddleOCR-VL-0.9B reads each region; output is Markdown and JSON.
- Fig. 2 of Cui et al., PaddleOCR-VL, arXiv:2510.14528, licensed CC BY 4.0
- [image] PaddleOCR-VL overview: documents go to PP-DocLayoutV2 for layout analysis with positions, categories and reading order, then in batches to PaddleOCR-VL-0.9B, a vision encoder plus ERNIE-4.5-0.3B decoder prompted for OCR, table, formula or chart recognition, and the results are written as Markdown and JSON

**Speaker notes.** The overview figure of the PaddleOCR-VL report, showing the two stages described on the previous slide.

### 21. Benchmarks now score the whole parse (`omnidocbench`)

**Point.** OmniDocBench scores whole parses; two reported overall scores with their caveats.

**On the slide:**

- Today · evaluation
- OmniDocBench (Dec 2024)
- Pages from nine document sources, from academic papers and textbooks to handwritten notes and dense newspapers.
- 19 layout categories and 15 attribute labels. Version 1.0 has 981 pages; version 1.5 adds 374 for 1,355.
- It scores full-page parses and single tasks such as layout detection, for pipelines and end-to-end vision-language models alike.
- 92.86
- PaddleOCR-VL, overall score on OmniDocBench v1.5 (its own report, Table 2)
- 90.67
- MinerU2.5, same benchmark (Table 5 of its report; also listed in PaddleOCR-VL’s Table 2)
- Overall = a weighted mix of text, formula and table scores.
- OmniDocBench, arXiv:2412.07626, abstract, §1, §3 · PaddleOCR-VL, arXiv:2510.14528, §4, Table 2 · MinerU2.5, arXiv:2509.22186, Table 5

**Speaker notes.** As systems began to output whole pages, benchmarks followed. OmniDocBench, from December 2024, covers nine document sources, including handwritten notes and densely typeset newspapers, with 19 layout categories and 15 attribute labels, and evaluates both pipeline tools and end-to-end VLMs. Version 1.0 has 981 pages; version 1.5 adds 374 documents for 1,355 pages and scores formulas with CDM. The two numbers are the overall scores reported in the PaddleOCR-VL and MinerU2.5 papers on version 1.5. They are reported, not reproduced, and they are not layout scores: the overall score combines text, formula and table metrics. The benchmark also has task-level evaluation, where layout detection is scored on its own.

## What is still open.

### 22. What is still open (`open`)

**Point.** Open problems: reading order, historical pages, robustness.

**On the slide:**

- Open problems
- Reading order
- Not always one sequence: magazines and newspapers need ordered and unordered groups (Clausner et al., 2013).
- ReadingBank (2021): 500,000 page images with reading order. PP-DocLayoutV2 (2025) predicts it with the layout.
- Historical pages
- The IMPACT collection: about 700,000 page images, 17th to early 20th century, 25 languages, 11 scripts.
- The 2011 and 2013 competitions still called for robust methods for historical documents.
- Robustness
- RoDLA (2024): 36 kinds of document perturbation over 450,000 images from three datasets.
- On DocLayNet, detectors score 6–10% below the agreement between human annotators.
- Clausner, Pletschacher & Antonacopoulos, ICDAR 2013 pp. 688–692 · LayoutReader, arXiv:2108.11591 · PaddleOCR-VL §2.1 · HNLA 2013 §2 · RoDLA, arXiv:2403.14442 · DocLayNet §5

**Speaker notes.** Three problems run through the whole history and are still open. Reading order: Clausner and colleagues showed in 2013 that it is not always a single list; complex layouts need groups of regions, some ordered and some not. Deep models only took it on once data existed: ReadingBank, from 2021, has reading order for 500,000 document images, built from the XML of Word documents. PP-DocLayoutV2 now predicts reading order together with regions. Historical pages: the IMPACT collection used in the 2013 newspaper competition holds about 700,000 page images from 15 content holders, in 25 languages and 11 scripts, and the competition reports end by calling for methods robust to historical idiosyncrasies. Robustness: RoDLA, from 2024, is described by its authors as the first robustness benchmark for layout models, with 36 perturbations. And on DocLayNet, the detectors were 6 to 10% below human agreement.

### 23. The same three questions since 1982 (`closing`)

**Point.** Close on the three questions and point to sources.md.

**On the slide:**

- Summary
- Where are the regions? What is each one? In what order is it read? Rules, then learned detectors, now vision-language parsers have each answered them in turn, and reading order, historical pages and robustness are still the hard cases.
- Every date, name and number in this deck is listed with its source in sources.md.
- Thank you

**Speaker notes.** To close: the questions have not changed since the 1980s; what has changed is how the answers are computed, from hand-written rules to models trained on large datasets to parsers that answer them inside one system. Every date, name and number in the deck is listed in sources.md with the primary source and a location, so anyone can check a claim or reuse a slide.
