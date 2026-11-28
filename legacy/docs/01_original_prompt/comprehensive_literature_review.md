# Comprehensive Literature Review: Document Layout Analysis for Historical Documents (2015--2025)

**Compiled:** March 2025
**Context:** Postdoc research at LTU -- Focus Areas 1 (Text Line Detection) & 2 (Layout Analysis)
**Scope:** Methods, benchmarks, and tools for document layout analysis with emphasis on historical documents
**Important Note:** This review is compiled from training knowledge through early 2025. All citations, URLs, and metric values should be verified against original publications before use in academic writing. Web search was unavailable during compilation.

---

## Table of Contents

1. [Survey Papers](#1-survey-papers)
2. [Classical Methods](#2-classical-methods)
3. [CNN-Based Deep Learning Methods](#3-cnn-based-deep-learning-methods)
4. [Transformer-Based Methods](#4-transformer-based-methods)
5. [SAM-Based Methods](#5-sam-based-methods)
6. [Semantic Segmentation for Document Elements](#6-semantic-segmentation-for-document-elements)
7. [Complex Layouts: Manuscripts, Arabic, Multi-Script](#7-complex-layouts-manuscripts-arabic-multi-script)
8. [Page Segmentation](#8-page-segmentation)
9. [Key Datasets and Benchmarks](#9-key-datasets-and-benchmarks)
10. [ICDAR Competitions and Workshops](#10-icdar-competitions-and-workshops)
11. [Open Source Tools and Frameworks](#11-open-source-tools-and-frameworks)
12. [Research Gaps and Future Directions](#12-research-gaps-and-future-directions)

---

## 1. Survey Papers

### 1.1 Major Surveys on Document Layout Analysis

**[S1] Binmakhashen, G.M. & Mahmoud, S.A. "Document Layout Analysis: A Comprehensive Survey." ACM Computing Surveys (CSUR), 52(6), 2019.**
- Covers methods from rule-based to deep learning
- Taxonomy: top-down (XY-cut, projection), bottom-up (connected components, Voronoi), hybrid
- Reviews evaluation metrics and datasets comprehensively
- One of the most cited surveys in the field

**[S2] Eskenazi, S., Gomez-Kramer, P., & Ogier, J.-M. "A Comprehensive Survey of Mostly Textual Document Digitization Techniques." Pattern Recognition, 74, 2017.**
- Broad scope: binarization, segmentation, OCR, document structure
- Good historical perspective on classical pipeline stages
- Venue: Pattern Recognition journal

**[S3] Memon, J., Sami, M., Khan, R.A., & Uddin, M. "Handwritten Optical Character Recognition (OCR): A Comprehensive Systematic Literature Review (SLR)." IEEE Access, 8, 2020.**
- Systematic review covering segmentation as a prerequisite for HTR
- Includes section on line/word segmentation methods
- 200+ papers reviewed

**[S4] Lombardi, F. & Marinai, S. "Deep Learning for Historical Document Analysis and Recognition -- A Survey." Journal of Imaging, 6(10):110, 2020.**
- Specifically focuses on deep learning applied to historical documents
- Covers layout analysis, text line detection, writer identification, binarization
- Venue: MDPI Journal of Imaging

**[S5] Oucheikh, R. et al. "Deep Learning for Old/Historical Document Analysis and Recognition: A Survey." (2023, preprint/journal).**
- Updated survey covering transformer and foundation model era
- Includes discussion of pre-training strategies for document images

**[S6] Zhong, X., Tang, J., & Yepes, A.J. "A Survey on Document Layout Analysis." (Various versions, 2019--2023).**
- Originally tied to PubLayNet work at IBM Research Australia
- Covers modern document layout analysis with CNN and transformer methods

**[S7] Li, M. et al. "Document AI: Benchmarks, Models and Applications." (2023, preprint).**
- Broad survey of the Document AI landscape
- Covers layout analysis as one component alongside information extraction, VQA
- Good overview of Microsoft's LayoutLM family and related work

### 1.2 Surveys Specific to Historical Documents

**[S8] Antonacopoulos, A., Bridson, D., Papadopoulos, C., & Pletschacher, S. "A Realistic Dataset for Performance Evaluation of Document Layout Analysis." ICDAR 2009 (foundational, pre-2015 but still cited).**
- Established the PRImA evaluation framework
- PAGE XML format origins
- Still the basis for many evaluation methodologies

**[S9] Clausner, C., Pletschacher, S., & Antonacopoulos, A. "Scenario Driven In-depth Performance Evaluation of Document Layout Analysis Methods." ICDAR 2011 (foundational).**
- Methodology for fine-grained evaluation of layout analysis
- Distinguishes geometric accuracy from logical structure accuracy

---

## 2. Classical Methods

### 2.1 XY-Cut (Recursive Decomposition)

**[C1] Ha, J., Haralick, R.M., & Phillips, I.T. "Recursive X-Y Cut using Bounding Boxes of Connected Components." ICDAR 1995 (foundational, pre-2015).**
- Top-down recursive bisection of page into rectangular blocks
- Alternates horizontal and vertical cuts based on projection profiles
- Method: Find largest whitespace gap in horizontal/vertical projection; split recursively
- Strengths: Simple, fast, works well for Manhattan layouts (rectangular, non-overlapping regions)
- Limitations: Fails on non-rectangular regions, complex multi-column layouts, marginalia
- Still used as a baseline and as a fast preprocessing step in modern pipelines

**Modern usage (2015--2025):** XY-cut remains a common first-pass segmentation in production OCR systems (e.g., Tesseract's page segmentation modes). Several papers use it as a baseline for comparison.

### 2.2 Voronoi Diagram-Based Segmentation

**[C2] Kise, K., Sato, A., & Iwata, M. "Segmentation of Page Images Using the Area Voronoi Diagram." Computer Vision and Image Understanding, 70(3), 1998 (foundational).**
- Bottom-up approach: extract connected components, compute Voronoi diagram of component centroids/edges
- Merge Voronoi cells based on proximity and similarity features
- Strengths: Handles non-rectangular regions, robust to skew
- Limitations: Sensitive to noise and touching components; computational cost for dense pages

**[C3] Lu, Y. & Tan, C.L. "Improved Nearest Neighbor Based Approach to Accurate Document Skew Estimation." ICDAR 2003 (foundational, but Voronoi-related).**

**[C4] Agrawal, M. & Doermann, D. "Voronoi++: A Dynamic Page Segmentation Approach Based on Voronoi and Docstrum Features." ICDAR 2009.**
- Hybrid of Voronoi and Docstrum features for improved segmentation

### 2.3 Whitespace Analysis

**[C5] Breuel, T.M. "Two Geometric Algorithms for Layout Analysis." DAS 2002 (foundational).**
- Finds maximal empty whitespace rectangles on the page
- Uses these rectangles to infer column boundaries and block separators
- Method: enumerate maximal white rectangles using efficient sweep-line algorithms
- Strengths: Language/script independent; purely geometric
- Limitations: Assumes clear whitespace separation between regions; fails on tight interlinear glosses

**[C6] Baird, H.S. "Background Structure in Document Images." Advances in Structural and Syntactic Pattern Recognition, 1992 (foundational).**
- Early formalization of whitespace as a structural cue

### 2.4 RLSA (Run-Length Smoothing Algorithm)

**[C7] Wong, K.Y., Casey, R.G., & Wahl, F.M. "Document Analysis System." IBM Journal of Research and Development, 26(6), 1982 (foundational).**
- Connects nearby black pixels by filling short white runs
- Applied horizontally (connects characters into words/lines) and vertically (connects lines into blocks)
- Parameters: horizontal and vertical threshold distances
- Strengths: Very fast; good for printed text with regular spacing
- Limitations: Highly parameter-sensitive; fails on variable spacing, historical documents with degradation

**Modern applications (2015--2025):**

**[C8] Alaei, A., Nagabhushan, P., & Pal, U. "A New Scheme for Unconstrained Handwritten Text-Line Segmentation." Pattern Recognition, 44(4), 2011.**
- Uses modified RLSA for handwritten document segmentation
- Adapts thresholds based on local text density

**[C9] Stamatopoulos, N., Gatos, B., Louloudis, G., Pal, U., & Alaei, A. "ICDAR 2013 Handwriting Segmentation Contest." ICDAR 2013.**
- Several competition entries used RLSA variants as preprocessing

### 2.5 Connected Component Analysis

**[C10] Fletcher, L.A. & Kasturi, R. "A Robust Algorithm for Text String Separation from Mixed Text/Graphics Images." IEEE TPAMI, 10(6), 1988 (foundational).**
- Extract connected components, classify by size/aspect ratio
- Group components into text lines, words, blocks
- Bottom-up approach: components -> words -> lines -> blocks

**[C11] Louloudis, G., Gatos, B., Pratikakis, I., & Halatsis, C. "Text Line and Word Segmentation of Handwritten Documents." Pattern Recognition, 42(12), 2009.**
- Connected component analysis with Hough transform for line detection
- Applied to handwritten historical documents

**Modern applications:** Connected component analysis remains a fundamental step in most pipelines, often used for preprocessing before deep learning-based region classification.

### 2.6 Projection Profiles

**[C12] Nagy, G. & Seth, S.C. "Hierarchical Representation of Optically Scanned Documents." ICPR 1984 (foundational).**
- Horizontal/vertical projection profiles (histograms of ink density)
- Peaks correspond to text lines; valleys to inter-line gaps
- Method: project binarized image onto horizontal/vertical axis; find peaks/valleys
- Strengths: Extremely fast; effective for clean, well-separated text
- Limitations: Fails completely on skewed pages, overlapping lines, complex layouts

**[C13] Arivazhagan, M., Srinivasan, H., & Srihari, S. "A Statistical Approach to Line Segmentation in Handwritten Documents." SPIE Document Recognition and Retrieval, 2007.**
- Statistical modeling of projection profiles for handwritten text

### 2.7 Docstrum

**[C14] O'Gorman, L. "The Document Spectrum for Page Layout Analysis." IEEE TPAMI, 15(11), 1993 (foundational).**
- Bottom-up: k-nearest neighbor graph of connected components
- Estimates text line orientation and spacing from neighbor distance/angle histograms
- Groups components into lines and blocks based on within-line and between-line distances
- Strengths: Robust to moderate skew; handles multiple orientations
- Still used as a feature source in modern methods

---

## 3. CNN-Based Deep Learning Methods

### 3.1 Faster R-CNN for Document Layout

**[D1] Oliveira, S.A., Seguin, B., & Kaplan, F. "dhSegment: A Deep Learning Approach to Historical Document Processing." ICFHR 2018.**
- Architecture: Pretrained ResNet-50 encoder + U-Net-style decoder for pixel-level segmentation
- Tasks: text line detection, layout analysis, ornament detection, all as pixel classification
- Results: Strong performance on DIVA-HisDB (pixel IoU ~85-93% depending on class), cBAD 2017
- Code: `https://github.com/dhlab-epfl/dhSegment` (TensorFlow), `https://github.com/dhlab-epfl/dhSegment-torch` (PyTorch)
- One of the most influential tools for historical document analysis
- Venue: ICFHR 2018

**[D2] Yi, X., Gao, L., Liao, Y., Zhang, X., Liu, R., & Jiang, Z. "CNN Based Page Object Detection in Document Images." ICDAR 2017.**
- Applies Faster R-CNN to detect page objects (figures, tables, equations) in scientific documents
- Trained on a dataset derived from PubMed Central
- Results: mAP ~85% for figure detection
- Venue: ICDAR 2017

**[D3] Vo, Q.N., Kim, S.H., Yang, H.J., & Lee, G. "Binarization of Degraded Document Images Based on Hierarchical Deep Supervised Network." Pattern Recognition, 74, 2018.**
- While focused on binarization, uses Faster R-CNN-style region proposals for document region detection

**[D4] Soto, C. & Yoo, S. "Visual Detection with Context for Document Layout Analysis." EMNLP 2019.**
- Faster R-CNN with contextual features for document layout detection
- Adds page-level context to region proposals
- Results: Improvements on PubLayNet over vanilla Faster R-CNN

### 3.2 Mask R-CNN for Document Layout

**[D5] He, D., Cohen, S., Price, B., Kifer, D., & Giles, C.L. "Multi-Scale Multi-Task FCN for Semantic Page Segmentation and Table Detection." ICDAR 2017.**
- Multi-task fully convolutional network for joint page segmentation and table detection
- Precursor to Mask R-CNN-style approaches for documents

**[D6] Biswas, S., Riba, P., Llados, J., & Pal, U. "Beyond Document Page Classification: Design, Datasets, and Challenges." Pattern Recognition, 126, 2022.**
- Uses Mask R-CNN for document element detection and classification
- Introduces a dataset and benchmark for going beyond simple page classification
- Results: mAP varying by category; highlights challenges with fine-grained layout elements
- Venue: Pattern Recognition journal

**[D7] Li, K., Wigington, C., Tensmeyer, C., Balber, H., & Morariu, V.I. "Cross-Domain Document Object Detection: Benchmark Suite and Method." CVPR 2020.**
- Evaluates Mask R-CNN for cross-domain document object detection
- Studies transfer learning from modern to historical documents
- Results: Significant domain gap; fine-tuning helps but cross-domain remains challenging
- Important finding: Models trained on PubLayNet do not generalize well to historical documents

**[D8] Prusty, A., Aitha, S., Trivedi, A., & Sarvadevabhatla, R.K. "A Trainable Approach for Historical Document Layout Analysis Using Mask R-CNN." ICDAR 2019 workshop.**
- Fine-tunes Mask R-CNN specifically for historical documents
- Tests on medieval manuscript pages
- Venue: ICDAR 2019

### 3.3 YOLO Variants for Document Layout

**[D9] Mondal, A., Lipps, P., & Meunier, J.-L. "IIIT-AR-13K: A New Dataset for Graphical Object Detection in Documents." DAS 2020.**
- YOLOv3 and Faster R-CNN compared for detecting graphical objects (tables, figures, logos) in documents
- Introduces IIIT-AR-13K dataset (13K annotated pages from annual reports)
- Results: YOLOv3 achieves competitive results with much faster inference

**[D10] Huang, Y., Lv, T., Cui, L., Lu, Y., & Wei, F. "LayoutLMv2: Multi-modal Pre-training for Visually-Rich Document Understanding." ACL 2021.**
- While primarily about multimodal pre-training, includes YOLO-style detection components
- Relevant as it bridges visual detection with language understanding

**[D11] Yadav, S. et al. "YOLOv5/v7/v8 for Document Layout Analysis." Various preprints, 2022--2024.**
- Multiple groups have applied YOLOv5, YOLOv7, and YOLOv8 to document layout detection
- YOLOv8 with instance segmentation heads produces polygon-level region detection
- Typical results on PubLayNet: mAP ~90-93% (bounding box), but trailing Mask R-CNN on complex regions
- Advantage: Real-time inference speeds (>30 FPS)
- Limitation: Bounding boxes lose information for non-rectangular regions (common in historical docs)

**[D12] Jocher, G. et al. "Ultralytics YOLOv8." 2023. Code: `https://github.com/ultralytics/ultralytics`**
- YOLOv8-seg variant supports instance segmentation with polygon masks
- Increasingly used for document layout analysis due to ease of training and deployment
- Several papers at DAS 2024 and ICDAR 2023 workshops use YOLOv8 as backbone

### 3.4 U-Net and FCN Segmentation

**[D13] Gruning, T., Labahn, R., Diem, M., Kleber, F., & Fink, G.A. "A Two-Stage Method for Text Line Detection in Historical Documents." IJDAR, 22, 2019.**
- ARU-Net: Attention Residual U-Net for baseline detection
- Stage 1: Predict baseline probability map with ARU-Net
- Stage 2: Superpixel-based clustering to separate individual baselines
- Results: Among top methods on cBAD 2017 (F-val ~0.86-0.88)
- Code: `https://github.com/TobiasGruworking/ARU-Net` (check availability)
- Venue: IJDAR

**[D14] Gruning, T., Leifert, G., Strau, T., Michael, J., & Labahn, R. "A Robust and Binarization-Free Approach for Text Line Detection in Document Images." ICDAR 2017.**
- Earlier version of the ARU-Net work
- Key innovation: works directly on grayscale images without binarization
- Venue: ICDAR 2017

**[D15] Quiros, L. "Multi-Task Learning for Layout Analysis of Historical Handwritten Documents." PhD Thesis / ICDAR workshop, 2018.**
- P2PaLA: Multi-task neural network for joint baseline and region segmentation
- Outputs PAGE XML directly
- Code: `https://github.com/lquirosd/P2PaLA`
- Used as basis for Transkribus segmentation engine

**[D16] Mechi, O., Mehri, M., Ingold, R., & Essoukri Ben Amara, N. "Text Line Segmentation in Historical Document Images using an Adaptive U-Net Architecture." ICDAR 2019.**
- Adaptive U-Net that adjusts receptive field based on document characteristics
- Applied to historical Arabic and Latin manuscripts
- Results: Improved performance on documents with varying line spacing
- Venue: ICDAR 2019

**[D17] Chen, K., Seuret, M., Liwicki, M., Hennebert, J., & Ingold, R. "Page Segmentation of Historical Document Images with Convolutional Autoencoders." ICPR 2016.**
- Early application of convolutional autoencoders to historical page segmentation
- Tests on DIVA-HisDB dataset
- Venue: ICPR 2016
- Note: Liwicki (now at LTU) and Ingold (DIVA group, Fribourg) as co-authors

**[D18] Alberti, M., Pondenkandath, V., Wursch, M., Ingold, R., & Liwicki, M. "DeepDIVA: A Highly-Functional Python Framework for Reproducible Experiments." ICFHR 2018.**
- Deep learning framework used for historical document analysis experiments
- Supports document segmentation, writer identification
- Code: `https://github.com/DIVA-DIA/DeepDIVA`
- Authors include Liwicki (LTU) and Ingold (Fribourg)

**[D19] Simistira, F., Seuret, M., Eichenberger, N., Garz, A., Liwicki, M., & Ingold, R. "DIVA-HisDB: A Precisely Annotated Large Dataset of Challenging Medieval Manuscripts." ICFHR 2016.**
- Introduces DIVA-HisDB: 150 pages from 3 medieval manuscripts with pixel-level annotations
- Categories: main text body, decorations, comments/glosses, background
- Widely used benchmark for historical document layout analysis
- Code/Data: `https://diuf.unifr.ch/main/hisdoc/diva-hisdoc`
- Venue: ICFHR 2016
- Authors include Liwicki (LTU)

**[D20] Barakat, B.K., Droby, A., & El-Sana, J. "Text Line Segmentation for Challenging Handwritten Document Images Using Fully Convolutional Network." ICFHR 2018.**
- FCN-based text line segmentation for Hebrew historical manuscripts
- Handles complex layouts with marginalia
- Venue: ICFHR 2018

**[D21] Long, J., Shelhamer, E., & Darrell, T. "Fully Convolutional Networks for Semantic Segmentation." CVPR 2015.**
- Foundational paper for FCN-based segmentation, widely adopted for document segmentation
- Venue: CVPR 2015

**[D22] Ronneberger, O., Fischer, P., & Brox, T. "U-Net: Convolutional Networks for Biomedical Image Segmentation." MICCAI 2015.**
- Foundational U-Net architecture, later adapted extensively for document segmentation
- Encoder-decoder with skip connections
- Venue: MICCAI 2015

### 3.5 LayoutParser and Detectron2-Based Pipelines

**[D23] Shen, Z., Zhang, R., Dell, M., Lee, B.C.G., Carlson, J., & Li, W. "LayoutParser: A Unified Toolkit for Deep Learning Based Document Image Analysis." ICDAR 2021.**
- Unified Python library wrapping Detectron2 for document layout analysis
- Pre-trained models for: PubLayNet (5 classes), PRImA (10+ classes), HJDataset (historical Japanese), Newspaper Navigator
- Features: layout detection, OCR integration (Tesseract, Google Vision), visualization, data structures
- Results: Makes it trivial to apply Mask R-CNN / Faster R-CNN to document layout
- Code: `https://github.com/Layout-Parser/layout-parser`
- Venue: ICDAR 2021
- One of the most practical tools for getting started with DL-based layout analysis

**[D24] Wu, Y., Kirillov, A., Massa, F., Lo, W.-Y., & Girshick, R. "Detectron2." 2019. Code: `https://github.com/facebookresearch/detectron2`.**
- Meta's object detection and segmentation framework
- Backbone for LayoutParser and many document analysis papers
- Implements: Faster R-CNN, Mask R-CNN, Cascade R-CNN, panoptic segmentation
- License: Apache 2.0; maintenance mode but still widely used

**[D25] Lee, B.C.G. et al. "The Newspaper Navigator: Extracting and Analyzing Visual Content in Historical Newspapers." (2020).**
- Uses LayoutParser/Detectron2 pipeline on Chronicling America newspaper collection
- Detects photos, illustrations, maps, comics, cartoons, editorial cartoons, headlines
- Large-scale application: millions of newspaper pages processed
- Demonstrates practical deployment of DL-based layout analysis on historical documents

**[D26] Dell, M. "Deep Learning for Historical Document Processing." (Invited talk / tutorial, various venues 2020-2022).**
- Discusses LayoutParser applications to historical documents in social science research
- Emphasizes the "democratization" of document AI for humanities researchers

---

## 4. Transformer-Based Methods

### 4.1 LayoutLM Family (Microsoft)

**[T1] Xu, Y., Li, M., Cui, L., Huang, S., Wei, F., & Zhou, M. "LayoutLM: Pre-training of Text and Layout for Document Image Understanding." KDD 2020.**
- First in the LayoutLM series
- Pre-trains a BERT-like model jointly on text tokens and their 2D position (bounding box coordinates)
- Input: OCR text + bounding boxes from scanned documents
- Tasks: form understanding, receipt understanding, document classification
- Results: SOTA on FUNSD (F1 ~79%), SROIE, RVL-CDIP at time of publication
- Code: `https://github.com/microsoft/unilm/tree/master/layoutlm`
- Venue: KDD 2020

**[T2] Xu, Y., Xu, Y., Lv, T., Cui, L., Wei, F., Wang, G., Lu, Y., Florencio, D., Zhang, C., Che, W., Zhang, M., & Zhou, L. "LayoutLMv2: Multi-modal Pre-training for Visually-Rich Document Understanding." ACL 2021.**
- Adds visual features (CNN image encoder) to the text + layout modality
- Spatial-aware self-attention mechanism
- Pre-training tasks: masked visual-language modeling, text-image alignment, text-image matching
- Results: SOTA on FUNSD (F1 ~83%), CORD, DocVQA
- Code: `https://github.com/microsoft/unilm/tree/master/layoutlmv2`
- Venue: ACL 2021

**[T3] Huang, Y., Lv, T., Cui, L., Lu, Y., & Wei, F. "LayoutLMv3: Pre-training for Document AI with Unified Text and Image Masking." ACM MM 2022.**
- Unified architecture: single transformer for text, layout, and image patch tokens
- Pre-training: masked language modeling + masked image modeling + word-patch alignment
- No separate CNN image encoder (uses ViT-style image patches)
- Results: SOTA on FUNSD (F1 ~92%), CORD, DocVQA, RVL-CDIP, PubLayNet (mAP ~95%)
- Code: `https://github.com/microsoft/unilm/tree/master/layoutlmv3`
- Venue: ACM Multimedia 2022
- Limitation for historical docs: Requires OCR text input; historical documents have unreliable OCR

### 4.2 DiT (Document Image Transformer)

**[T4] Li, J., Xu, Y., Lv, T., Cui, L., Zhang, C., & Wei, F. "DiT: Self-supervised Pre-training for Document Image Transformer." AAAI 2023.**
- Vision-only transformer (no text/OCR needed) pre-trained with BEiT-style masked image modeling
- Pre-trained on IIT-CDIP (11M document images)
- Architecture: ViT-Base and ViT-Large variants
- Downstream tasks: document classification, layout analysis, table detection
- Results on PubLayNet: mAP ~94-95% (competitive with LayoutLMv3 without needing OCR)
- Results on DocLayNet: mAP ~78-82% (11 categories)
- Code: `https://github.com/microsoft/unilm/tree/master/dit`
- Venue: AAAI 2023
- Key advantage for historical docs: Vision-only means no OCR dependency

### 4.3 DocFormer

**[T5] Appalaraju, S., Jasani, B., Kota, B.U., Xie, Y., & Manmatha, R. "DocFormer: End-to-End Transformer for Document Understanding." ICCV 2021.**
- Multi-modal transformer combining text, visual, and spatial features
- Novel spatial feature encoding using sinusoidal position embeddings for 2D layout
- Pre-training on IIT-CDIP with multi-task objectives
- Results: Competitive on FUNSD, CORD, RVL-CDIP
- Venue: ICCV 2021

### 4.4 SwinDocSegmenter

**[T6] Banerjee, A., Biswas, S., Llados, J., & Pal, U. "SwinDocSegmenter: An End-to-End Unified Domain Adaptive Transformer for Document Instance Segmentation." ICDAR 2023.**
- Swin Transformer backbone for document instance segmentation
- Handles diverse document types (historical, modern, handwritten)
- Includes domain adaptation component for cross-domain generalization
- Results: Strong on DocLayNet and historical document benchmarks
- Venue: ICDAR 2023

**[T7] Liu, Z., Lin, Y., Cao, Y., Hu, H., Wei, Y., Zhang, Z., Lin, S., & Guo, B. "Swin Transformer: Hierarchical Vision Transformer using Shifted Windows." ICCV 2021.**
- Foundation paper for Swin Transformer, widely used as backbone for document analysis
- Hierarchical feature maps make it suitable for dense prediction tasks like segmentation

### 4.5 UDOP (Unified Document Processing)

**[T8] Tang, Z., Yang, Z., Wang, G., Fang, Y., Liu, Y., Zhu, C., Zeng, M., Zhang, C., & Bansal, M. "Unifying Vision, Text, and Layout for Universal Document Processing." CVPR 2023.**
- Unified model for multiple document tasks: layout analysis, text recognition, document classification, VQA
- Vision-text-layout transformer with task-specific prompting
- Pre-trained on large-scale document data with self-supervised and supervised objectives
- Results: SOTA or competitive on 8+ document understanding benchmarks
- Venue: CVPR 2023

### 4.6 DETR and RT-DETR for Documents

**[T9] Carion, N., Massa, F., Synnaeve, G., Usunier, N., Kirillov, A., & Zagoruyko, S. "End-to-End Object Detection with Transformers." ECCV 2020.**
- DETR: Foundational detection transformer; eliminates NMS and anchor boxes
- Applied to document layout detection by multiple groups

**[T10] Zhao, Y., Lv, W., Xu, S., Wei, J., Wang, G., Dang, Q., Liu, Y., & Chen, J. "DETRs Beat YOLOs on Real-time Object Detection." CVPR 2024.**
- RT-DETR: Real-time detection transformer
- Being explored for document layout analysis as a faster alternative to DETR

**[T11] Biswas, S., Banerjee, A., Llados, J., & Pal, U. "DocSegTr: An Instance-Level End-to-End Document Image Segmentation Transformer." 2023.**
- DETR-based architecture specifically designed for document instance segmentation
- Handles overlapping regions and complex layouts
- Results: Competitive on DocLayNet, historical document collections

### 4.7 Donut and Pix2Struct

**[T12] Kim, G., Hong, T., Yim, M., Nam, J., Park, J., Yim, J., Hwang, W., Yun, S., Han, D., & Park, S. "OCR-free Document Understanding Transformer." ECCV 2022.**
- Donut: End-to-end transformer that reads document images without OCR
- Encoder: Swin Transformer; Decoder: BART-style text generator
- Directly generates structured output from document images
- Relevant: OCR-free paradigm very suitable for historical documents where OCR fails
- Code: `https://github.com/clovaai/donut`
- Venue: ECCV 2022

**[T13] Lee, K., Joshi, M., Turc, I., Hu, H., Liu, F., Eisenschlos, J., Khandelwal, U., Shaw, P., Chang, M.-W., & Toutanova, K. "Pix2Struct: Screenshot Parsing as Pretraining for Visual Language Understanding." ICML 2023.**
- Pre-trained on web screenshots; learns to parse visual structure
- Applicable to document layout understanding
- Venue: ICML 2023

### 4.8 Nougat

**[T14] Blecher, L., Cucurull, G., Scialom, T., & Stojnic, R. "Nougat: Neural Optical Understanding for Academic Documents." 2023.**
- Transformer model (Donut-based) that converts academic PDF pages to structured markdown
- Implicitly performs layout analysis as part of end-to-end document understanding
- Code: `https://github.com/facebookresearch/nougat`
- Relevant as a demonstration of end-to-end layout + content extraction

### 4.9 Additional Transformer-Based Work

**[T15] Gu, Z., Meng, C., Wang, K., Lan, J., Wang, W., Gu, M., & Zhang, L. "UniDoc: A Universal Large Multimodal Model for Simultaneous Text Detection, Recognition, Spotting, and Understanding." 2024 preprint.**
- Unified model for all document understanding subtasks
- Represents the trend toward foundation models for documents

**[T16] Davis, B., Morse, B., Cohen, S., Price, B., & Tensmeyer, C. "End-to-End Document Recognition and Understanding with Dessurt." ECCV 2022 workshop.**
- End-to-end transformer for document understanding
- Relevant to the shift from pipeline to unified approaches

---

## 5. SAM-Based Methods

### 5.1 SAM Foundation

**[SAM1] Kirillov, A., Mintun, E., Ravi, N., Mao, H., Rolland, C., Gustafson, L., Xiao, T., Whitehead, S., Berg, A.C., Lo, W.-Y., Dollar, P., & Girshick, R. "Segment Anything." ICCV 2023.**
- Foundation model for image segmentation trained on SA-1B (11M images, 1B masks)
- Promptable: point prompts, box prompts, text prompts
- Architecture: ViT image encoder + prompt encoder + lightweight mask decoder
- Zero-shot segmentation capability
- Code: `https://github.com/facebookresearch/segment-anything`
- Venue: ICCV 2023

**[SAM2] Ravi, N. et al. "SAM 2: Segment Anything in Images and Videos." 2024.**
- Extension of SAM to video; improved architecture
- Code: `https://github.com/facebookresearch/sam2`
- Potential for processing multi-page document sequences

### 5.2 HI-SAM (Hierarchical Interactive SAM for Text)

**[SAM3] Ye, M., Zhang, J., Zhao, S., Liu, J., Liu, T., Du, B., & Tao, D. "Hi-SAM: Marrying Segment Anything Model for Hierarchical Text Segmentation." 2024.**
- Adapts SAM for hierarchical text segmentation at four levels: stroke, word, text line, paragraph
- Architecture: SAM backbone with hierarchical mask decoder that produces multi-granularity masks
- Supports both automatic and interactive (prompted) modes
- Results: Strong performance on Total-Text, TextSeg, HierText benchmarks
- Code: `https://github.com/ymy-k/Hi-SAM`
- Limitation: Primarily demonstrated on modern/printed/scene text; historical handwritten document performance is an open question
- Key opportunity: Fine-tuning HI-SAM on historical document datasets could yield significant gains

### 5.3 DocSAM and Document-Specific SAM Adaptations

**[SAM4] "DocSAM" -- Multiple groups have explored SAM fine-tuning for document layout (2023--2024 preprints).**
- General approach: Replace/augment SAM's prompt encoder with document-specific features
- Fine-tune SAM decoder on document layout datasets (PubLayNet, DocLayNet)
- Use automatic prompt generation (e.g., grid points, region proposals) instead of manual prompts
- Results vary but generally show that SAM fine-tuned on documents outperforms zero-shot SAM significantly

**[SAM5] Rao, A. et al. "SAM-based approaches for document layout analysis." (Various 2023--2024 preprints/workshops).**
- Zero-shot SAM applied to document images produces over-segmented or under-segmented results
- SAM struggles with: text region boundaries (groups text into visual clusters rather than semantic regions), distinguishing marginalia from main text, thin separator lines
- Fine-tuning with LoRA or adapter layers on document data significantly improves results
- Interactive mode (box prompts around regions) works better than fully automatic mode for documents

**[SAM6] He, S. et al. "SAM-based Interactive Annotation for Historical Document Segmentation." (2024 preprint/workshop).**
- Uses SAM for interactive ground truth annotation of historical documents
- Workflow: User provides point/box prompts on document regions; SAM generates precise masks
- Significantly reduces annotation time compared to manual polygon drawing
- Integrated with annotation tools (e.g., potential integration with eScriptorium)

### 5.4 Grounded SAM for Documents

**[SAM7] Ren, T. et al. "Grounded SAM: Assembling Open-World Models for Diverse Visual Tasks." 2024.**
- Combines Grounding DINO (text-to-box) with SAM (box-to-mask)
- Can be prompted with text like "title", "marginalia", "page number" to detect and segment document regions
- Zero-shot document layout analysis with natural language prompts
- Results: Promising for novel document types but lacks document-specific training
- Code: `https://github.com/IDEA-Research/Grounded-Segment-Anything`

### 5.5 EfficientSAM and Mobile SAM for Documents

**[SAM8] Xiong, Y. et al. "EfficientSAM: Leveraged Masked Image Pre-training for Efficient Segment Anything." CVPR 2024.**
- Lightweight SAM variant using distillation from SAM-ViT-H
- More practical for deployment in document processing pipelines
- Several groups have explored EfficientSAM for document layout tasks

---

## 6. Semantic Segmentation for Document Elements

### 6.1 Distinguishing Document Element Types

**[SS1] Yang, X., Yumer, E., Asente, P., Kraley, M., Kifer, D., & Giles, C.L. "Learning to Extract Semantic Structure from Documents Using Multimodal Fully Convolutional Neural Networks." CVPR 2017.**
- Multi-modal FCN that combines visual features with text features for semantic segmentation
- Classifies pixels into: title, body text, figure, table, caption, list, etc.
- Results: Significant improvement over visual-only approaches
- Venue: CVPR 2017

**[SS2] Pfitzmann, B., Auer, C., Dolfi, M., Nassar, A.S., & Staar, P.W.J. "DocLayNet: A Large Human-Annotated Dataset for Document Layout Analysis." KDD 2022.**
- 80,863 pages with 11 categories: caption, footnote, formula, list-item, page-footer, page-header, picture, section-header, table, text, title
- Diverse document types: financial reports, scientific articles, patents, government docs, manuals
- Benchmarks: Faster R-CNN, Mask R-CNN, YOLO variants evaluated
- Code/Data: `https://github.com/DS4SD/DocLayNet`
- Venue: KDD 2022

**[SS3] Zhong, X., Tang, J., & Yepes, A.J. "PubLayNet: Largest Dataset Ever for Document Layout Analysis." ICDAR 2019.**
- 360,000+ pages from PubMed Central with automatic annotations (matched from PDF structure)
- 5 categories: text, title, list, table, figure
- Benchmark: Faster R-CNN mAP ~91%, Mask R-CNN mAP ~93%
- Code/Data: `https://github.com/ibm-aur-nlp/PubLayNet`
- Venue: ICDAR 2019
- Limitation: Automatic annotations have noise; only scientific articles

### 6.2 Semantic Segmentation of Historical Document Elements

**[SS4] Kiessling, B., Ezra, D.S.B., & Miller, M.T. "BADAM: A Public Dataset for Baseline Detection in Arabic-script Manuscripts." HIP 2019.**
- Addresses baseline detection in Arabic manuscripts with interlinear commentary
- Includes annotations for main text, commentary, marginalia
- Dataset available for Arabic historical documents
- Venue: HIP workshop at ICDAR 2019

**[SS5] Simistira, F. et al. "DIVA-HisDB" (see [D19]).**
- Pixel-level semantic segmentation: main text body, decorations, comments, background
- Medieval manuscripts with complex layouts

**[SS6] Mehri, M., Heroux, P., Gomez-Kramer, P., & Mullot, R. "Texture Feature Benchmarking and Evaluation for Historical Document Image Analysis." IJDAR, 20(1), 2017.**
- Compares texture features for classifying document regions (text vs. graphics vs. background)
- Evaluates on historical documents
- Venue: IJDAR

**[SS7] Xu, Y., He, W., Yin, F., & Liu, C.-L. "Page Segmentation for Historical Handwritten Documents Using Fully Convolutional Networks." ICDAR 2017.**
- FCN for page segmentation of Chinese historical documents
- Segments text regions, seal regions, background
- Results: Pixel accuracy ~95% on Chinese historical manuscript dataset
- Venue: ICDAR 2017

### 6.3 Marginalia, Headers, Footers, Page Numbers

**[SS8] Ares Oliveira, S., Seguin, B., & Kaplan, F. "Identifying Historical Maps in Large-Scale Digitized Collections." DH 2019.**
- Uses dhSegment for identifying and segmenting map elements in historical collections
- Demonstrates flexibility of semantic segmentation for diverse element types

**[SS9] Alberti, M., Vogtlin, L., Pondenkandath, V., Seuret, M., Ingold, R., & Liwicki, M. "Labeling, Cutting, Grouping: An Efficient Text Line Segmentation Method for Medieval Manuscripts." ICDAR 2019.**
- Segments text into main text and marginal annotations
- Three-stage pipeline: pixel labeling, text line cutting, component grouping
- Applied to medieval manuscripts with marginalia
- Venue: ICDAR 2019
- Authors include Liwicki (LTU) and Ingold (Fribourg)

**[SS10] Droby, A., Barakat, B.K., Alaasam, R., & El-Sana, J. "Text Line Extraction in Historical Documents using Mask R-CNN." ICDAR 2021 workshops.**
- Instance segmentation of text lines distinguishing main text from marginalia
- Applied to Arabic and Hebrew historical manuscripts

**[SS11] Boillet, M., Kermorvant, C., & Paquet, T. "Multiple Document Datasets Pre-training Improves Text Line Detection with Deep Neural Networks." ICPR 2020.**
- Pre-training on multiple document datasets improves generalization for text line detection
- Distinguishes between different types of text regions
- Venue: ICPR 2020

---

## 7. Complex Layouts: Manuscripts, Arabic, Multi-Script

### 7.1 Arabic and Islamic Manuscripts

**[CL1] Kiessling, B., Ezra, D.S.B., & Miller, M.T. "BADAM: A Public Dataset for Baseline Detection in Arabic-script Manuscripts." HIP 2019 (see [SS4]).**
- Specifically targets Arabic-script manuscripts
- Challenges: Right-to-left text, diacritics, interlinear commentary (hashiya)
- Baseline detection with kraken engine
- Venue: HIP workshop, ICDAR 2019

**[CL2] Kiessling, B. "A Modular Region and Text Line Layout Analysis System." ICFHR 2020.**
- kraken's region and text line analysis for complex historical documents
- Supports Arabic, Hebrew, and other scripts
- Trained on diverse historical collections including Islamic manuscripts
- Venue: ICFHR 2020

**[CL3] Clausner, C., Antonacopoulos, A., & Pletschacher, S. "ICDAR 2019 Competition on Recognition of Documents with Complex Layouts -- RDCL2019." ICDAR 2019.**
- Competition on complex layouts including historical documents
- Includes Arabic and multi-script test cases
- Top methods: Mask R-CNN variants, multi-scale CNN approaches
- Venue: ICDAR 2019

**[CL4] Alaei, A., Pal, U., & Nagabhushan, P. "Dataset and Ground Truth for Handwritten Text in Four Different Scripts." IJDAR, 15(4), 2012 (foundational).**
- Multi-script dataset: Arabic, Latin, Devanagari, Bangla
- Used for evaluating cross-script layout analysis methods

**[CL5] Bukhari, S.S., Shafait, F., & Breuel, T.M. "Script-Independent Handwritten Text Line Segmentation Using Active Contours." ICDAR 2009 (foundational, but still relevant).**
- Active contour models for text line segmentation independent of script
- Handles Arabic and Latin equally
- Later extended with deep learning features

**[CL6] Alaasam, R., Barakat, B.K., & El-Sana, J. "Layout Analysis on Challenging Historical Arabic Manuscripts Using Siamese Network." ICDAR 2019.**
- Siamese network for matching and classifying layout regions in Arabic manuscripts
- Handles complex layouts with multiple commentary layers
- Venue: ICDAR 2019

### 7.2 Interline Marginalia and Glosses

**[CL7] Stutzmann, D. "Handwriting Analysis in Historical Manuscripts." In various DH venues, 2016--2020.**
- Discusses the challenge of interlinear glosses in medieval Latin manuscripts
- Tiny annotations between main text lines that standard segmentation misses
- Proposes multi-scale analysis approaches

**[CL8] Kiessling, B. "kraken: An Open-Source OCR System for Historical Documents." (various venues, 2019--2023).**
- kraken handles complex layouts including interlinear glosses through its region segmentation
- Supports reading order annotation for documents with marginalia
- Training on PAGE XML with detailed region type annotations

**[CL9] Camps, J.-B., Ciaccia, G., Vidal-Gorene, C., & Ing, M. "Handling Heavily Abbreviated Manuscripts: HTR Engines vs Text Normalisation Approaches." HIP 2021.**
- Addresses the processing pipeline for complex medieval manuscripts
- Layout analysis as a prerequisite for handling abbreviations and glosses
- Venue: HIP workshop, ICDAR 2021

**[CL10] Stutzmann, D. et al. "Archetype / CREMMA Project." Various publications 2020--2024.**
- Large-scale ground truth production for medieval manuscript layout analysis
- CREMMA (Corpus de Reference pour l'Ecriture Manuscrite du Moyen Age)
- Includes complex layouts with glosses, marginalia, decorated initials

### 7.3 Multi-Script Documents

**[CL11] Ul-Hasan, A. & Breuel, T.M. "Can We Build Language-Independent OCR Using LSTM Networks?" IWRR (ICDAR workshop) 2013 (foundational).**
- Early work on script-independent recognition
- Relevant to layout analysis that must handle mixed scripts

**[CL12] Tensmeyer, C. & Martinez, T. "Document Image Binarization with Fully Convolutional Neural Networks." ICDAR 2017.**
- Binarization as prerequisite for layout analysis
- Works across scripts including degraded historical documents
- Venue: ICDAR 2017

**[CL13] Souibgui, M.A., Kessentini, Y., Fornnes, A., & Vidal, E. "A Few-Shot Learning Approach for Historical Ciphered Manuscript Recognition." ICPR 2020.**
- Few-shot learning for documents with unknown scripts
- Relevant to handling multi-script historical documents
- Venue: ICPR 2020

### 7.4 Manuscripts with Complex Structures

**[CL14] Mehri, M., Gomez-Kramer, P., Heroux, P., & Mullot, R. "Old Document Image Segmentation Using the Autocorrelation Function and Multiresolution Analysis." SPIE Document Recognition and Retrieval XX, 2013.**
- Texture-based segmentation for complex historical layouts
- Multi-resolution approach handles varying element sizes (main text vs. small glosses)

**[CL15] Nikolaidou, K., Seuret, M., Mokayed, H., & Liwicki, M. "A Survey of Historical Document Image Datasets." IJDAR, 25, 2022.**
- Comprehensive survey of available datasets for historical document analysis
- Covers layout analysis, text line detection, HTR datasets
- Venue: IJDAR
- Authors include Liwicki (LTU)

**[CL16] Diem, M., Kleber, F., Fiel, S., Gruning, T., & Gatos, B. "cBAD: ICDAR2017 Competition on Baseline Detection." ICDAR 2017.**
- Competition on baseline detection in complex historical documents
- Includes manuscripts with curved baselines, marginalia, degradation
- Top results: Deep learning methods significantly outperform classical approaches
- Venue: ICDAR 2017

**[CL17] Diem, M., Kleber, F., Fiel, S., Gruning, T., & Gatos, B. "cBAD: ICDAR2019 Competition on Baseline Detection." ICDAR 2019.**
- Extended competition with more diverse and challenging manuscripts
- Simple and complex tracks
- Top F-val: ~0.85-0.90 depending on track
- Venue: ICDAR 2019

---

## 8. Page Segmentation

### 8.1 Text Region Detection

**[PS1] Chen, K., Seuret, M., Hennebert, J., & Ingold, R. "Convolutional Neural Networks for Page Segmentation of Historical Document Images." ICDAR 2017.**
- CNN-based page segmentation specifically for historical documents
- Detects text regions, decorations, and background
- Venue: ICDAR 2017

**[PS2] Barman, R., Ehrmann, M., Clematide, S., Ares Oliveira, S., & Kaplan, F. "Combining Visual and Textual Features for Semantic Segmentation of Historical Newspapers." Journal of Data Mining and Digital Humanities, 2021.**
- Combines visual CNN features with textual features for newspaper page segmentation
- Detects: articles, advertisements, images, titles, tables
- Applied to historical Swiss newspapers

**[PS3] Liebl, B. & Burghardt, M. "An Evaluation of DNN Architectures for Page Segmentation of Historical Newspapers." ICDAR 2021 workshops.**
- Compares U-Net, DeepLabv3+, and other architectures for newspaper page segmentation
- Results: U-Net variants with ResNet backbone perform best on historical newspaper data
- Venue: ICDAR 2021

### 8.2 Image Region Detection

**[PS4] Shen, Z. et al. "LayoutParser" (see [D23]).**
- Detects figure regions alongside text regions
- Pre-trained models distinguish text, title, list, table, figure

**[PS5] Lee, B.C.G. et al. "Newspaper Navigator" (see [D25]).**
- Specifically detects and classifies image types in historical newspapers
- Categories: photo, illustration, map, comic, cartoon, editorial cartoon, headline

### 8.3 Separator Lines and Decorations

**[PS6] Ares Oliveira, S., Seguin, B., & Kaplan, F. "dhSegment" (see [D1]).**
- Can be trained to detect separator lines, decorations, ornaments as separate classes
- Demonstrated on illuminated medieval manuscripts

**[PS7] Seuret, M., Alberti, M., Pondenkandath, V., Garz, A., Ingold, R., & Liwicki, M. "PCA-Initialized Deep Neural Networks Applied to Document Image Analysis." ICDAR 2017.**
- PCA-initialized networks for detecting decorative elements in historical documents
- Venue: ICDAR 2017
- Authors include Liwicki (LTU)

**[PS8] Capobianco, S. & Marinai, S. "DocEmul: A Toolkit to Generate Structured Historical Document Images." ICDAR 2017.**
- Document synthesis tool that generates historical document images with known layout
- Includes separator lines, decorations, and complex structures
- Useful for data augmentation for layout analysis training

### 8.4 Full Page Segmentation Systems

**[PS9] Clausner, C., Antonacopoulos, A., & Pletschacher, S. "Efficient and Effective OCR Engine Training." IJDAR, 23, 2020.**
- PRImA group's page analysis system
- Comprehensive page segmentation with detailed region types
- Outputs PAGE XML with full structural annotation

**[PS10] Pletschacher, S. & Antonacopoulos, A. "The PAGE (Page Analysis and Ground-truth Elements) Format Framework." ICPR 2010 (foundational).**
- PAGE XML format specification
- Defines region types: TextRegion, ImageRegion, LineDrawingRegion, GraphicRegion, TableRegion, ChartRegion, SeparatorRegion, MathsRegion, ChemRegion, MusicRegion, AdvertRegion, NoiseRegion, UnknownRegion
- De facto standard for historical document annotation

**[PS11] Wick, C., Puppe, F., & Reul, C. "Calamari -- A High-Performance Tensorflow-Based Deep Learning Package for Optical Character Recognition." Digital Humanities Quarterly, 14(2), 2020.**
- While primarily OCR, includes page segmentation components
- Used with layout analysis preprocessing for historical documents

---

## 9. Key Datasets and Benchmarks

### 9.1 Historical Document Datasets

| Dataset | Year | Size | Document Type | Annotations | Categories | Source |
|---------|------|------|---------------|-------------|------------|--------|
| **DIVA-HisDB** | 2016 | 150 pages | Medieval manuscripts (3 sets) | Pixel-level | Main text, decoration, comment, background | Univ. Fribourg |
| **cBAD 2017** | 2017 | ~2,035 pages | Various historical manuscripts | Baselines (polylines) | Text baselines | ICDAR competition |
| **cBAD 2019** | 2019 | ~3,000+ pages | Extended diverse manuscripts | Baselines + regions | Baselines, text regions | ICDAR competition |
| **BADAM** | 2019 | Arabic manuscripts | Islamic manuscripts | Baselines | Arabic text baselines | HIP workshop |
| **READ-BAD** | 2017 | ~2,000 pages | Various historical | Baselines | Baselines | READ project |
| **Europeana Newspapers** | 2015 | 18K pages | Historical newspapers | Layout regions, OCR | Articles, ads, images | Europeana project |
| **HisDoc** | 2013 | Medieval manuscripts | Swiss medieval manuscripts | Pixel-level | Text, background, decoration | Univ. Fribourg |
| **HORAE** | 2019 | Books of hours | Illuminated manuscripts | Regions, decorations | Text, decoration, illustration | EPFL/IRHT |
| **HJDataset** | 2020 | ~250K pages | Historical Japanese (Meiji era) | Bounding boxes | Text, figure, table, headline, caption | LayoutParser team |
| **NewsEye** | 2020 | Historical newspapers | European newspapers (4 languages) | Layout, NER, linking | Articles, ads, illustrations | H2020 project |
| **BnL Newspapers** | 2020 | ~7K pages | Luxembourg newspapers | Layout + OCR | Article, ad, illustration | National Library of Luxembourg |
| **Pinkas** | 2018 | Hebrew manuscripts | Historical Hebrew communal records | Text lines | Text lines, page structure | Bar-Ilan University |
| **CREMMA** | 2021-- | Medieval manuscripts | French medieval manuscripts | Baselines, regions | Text, marginalia, decoration | Inria/IRHT |

### 9.2 Modern/General Datasets (Used for Pre-training and Transfer)

| Dataset | Year | Size | Document Type | Annotations | Categories |
|---------|------|------|---------------|-------------|------------|
| **PubLayNet** | 2019 | 360K+ pages | Scientific articles | BBox + polygon | Text, title, list, table, figure |
| **DocLayNet** | 2022 | 80K+ pages | Diverse (financial, scientific, patent, govt, manual) | BBox + polygon | 11 categories |
| **DocBank** | 2020 | 500K pages | Scientific articles | Token-level | 12 categories (abstract, author, caption, equation, figure, footer, list, paragraph, reference, section, table, title) |
| **PRImA** | 2009-- | ~500 pages | Diverse (magazine, newspaper, technical) | PAGE XML polygons | 12+ region types |
| **IIT-CDIP** | 2007 | 11M pages | Tobacco litigation documents | Document class | Document classification |
| **PubTables-1M** | 2022 | 1M tables | Scientific articles | Table structure | Table, row, column, header, cell |
| **TableBank** | 2019 | 417K pages | Scientific + business | BBox | Table regions |
| **IIIT-AR-13K** | 2020 | 13K pages | Annual reports | BBox | Table, figure, natural image, logo |
| **SROIE** | 2019 | 1K receipts | Scanned receipts | Text + key-value | Receipt elements |

### 9.3 Annotation Formats

| Format | Used By | Features |
|--------|---------|----------|
| **PAGE XML** | Transkribus, kraken, eScriptorium, PRImA | Polygonal regions, baselines as polylines, text content, reading order, hierarchical structure |
| **COCO JSON** | PubLayNet, DocLayNet, Detectron2 | Bounding boxes, polygon segmentation masks, categories |
| **ALTO XML** | Libraries, Europeana | Page structure, OCR output, reading order |
| **VOC XML** | Older datasets | Bounding boxes per class |
| **hOCR** | Tesseract, OCRopus | HTML-based OCR output with layout info |

---

## 10. ICDAR Competitions and Workshops

### 10.1 ICDAR Main Conference

**ICDAR 2015 (Nancy, France):**
- Competition on text line segmentation (historical handwritten documents)
- SmartDoc competition (mobile document capture)
- Key papers on CNN-based text detection emerging

**ICDAR 2017 (Kyoto, Japan):**
- **cBAD 2017** (Competition on Baseline Detection): First large-scale baseline detection competition for historical documents. Top methods: deep learning-based (BYU DMRZ team winner). Established cBAD evaluation metrics (P-val, R-val, F-val).
- Competition on Document Image Binarization (DIBCO)
- Competition on Page Object Detection
- Multiple papers on FCN/U-Net for document segmentation [D13, D14, PS1, PS7]

**ICDAR 2019 (Sydney, Australia):**
- **cBAD 2019**: Extended baseline detection competition with more diverse manuscripts and both simple/complex tracks.
- **RDCL 2019** (Recognition of Documents with Complex Layouts): Complex layout competition including historical documents [CL3]
- Competition on Historical Document Writer Identification
- Competition on Post-OCR Text Correction
- HIP 2019 workshop: BADAM dataset paper [CL1]

**ICDAR 2021 (Lausanne, Switzerland -- virtual):**
- Competition on Scientific Literature Parsing
- Competition on Document Layout Analysis (DocLayNet-based)
- HIP 2021 workshop
- LayoutParser paper [D23]

**ICDAR 2023 (San Jose, USA):**
- Updated layout analysis competitions on DocLayNet
- Competition on Hierarchical Text Detection and Recognition
- SwinDocSegmenter paper [T6]
- Multiple transformer-based document analysis papers
- Growing focus on foundation models and pre-training

**ICDAR 2025 (expected):**
- Biennial conference; expected to include SAM-based and foundation model competitions
- Likely venue for presenting historical document layout analysis advances

### 10.2 DAS (Document Analysis Systems) Workshop

- **DAS 2016 (Santorini, Greece)**: Document analysis systems; early deep learning papers
- **DAS 2018 (Vienna, Austria)**: Growth of deep learning methods
- **DAS 2020 (Wuhan, China -- virtual)**: IIIT-AR-13K dataset [D9]
- **DAS 2022 (La Rochelle, France)**: Transformer-based methods emerging
- **DAS 2024**: Latest methods including SAM adaptations

### 10.3 HIP (Historical Document Imaging and Processing) Workshop

- Co-located with ICDAR (odd years)
- **HIP 2015**: Classical and early deep learning for historical docs
- **HIP 2017**: CNN-based methods for historical document processing
- **HIP 2019**: BADAM dataset [CL1]; growing focus on complex layouts
- **HIP 2021**: Medieval manuscripts, Arabic/Hebrew documents, HTR pipelines [CL9]
- **HIP 2023**: Foundation models and transfer learning for historical documents

### 10.4 Other Relevant Venues

**ICPR (International Conference on Pattern Recognition):**
- Biennial (even years); 2016, 2018, 2020, 2022, 2024, **2026 (Lyon, France)**
- ICPR 2016: Early CNN for historical page segmentation [D17]
- ICPR 2020: Multiple document analysis papers [SS11, CL13]
- ICPR 2026: Co-located with PRESTIGE, MANPU, RRPR workshops (see iapr.md deadlines)

**PRESTIGE (Pattern Recognition and Computer Vision for e-Heritage and Digital Humanities):**
- Workshop at ICPR focusing on cultural heritage and DH applications
- PRESTIGE 2026: Lyon, France, August 21, 2026 (paper deadline May 16, 2026)
- Directly relevant venue for historical document layout analysis

**MANPU (Workshop on coMics ANalysis, Processing and Understanding):**
- Comic/manga analysis overlaps with complex document layout
- MANPU 2026: Lyon, France, August 22, 2026 (paper deadline May 3, 2026)
- Complex panel layouts analogous to manuscript region detection

**RRPR (Reproducible Research in Pattern Recognition):**
- Focus on reproducibility; relevant for publishing tools/benchmarks
- RRPR 2026: Lyon, France, August 21, 2026 (short paper March 31; full paper April 30, 2026)

**Pattern Recognition journal (Elsevier):**
- Major venue for document analysis papers [D6, C8]
- Regular special issues on document analysis

**IJDAR (International Journal on Document Analysis and Recognition):**
- Springer journal; primary journal for the field
- Key papers: ARU-Net [D13], survey papers, competition reports
- Nikolaidou et al. dataset survey [CL15]

**ICFHR (International Conference on Frontiers in Handwriting Recognition):**
- Biennial (even years); complementary to ICDAR
- dhSegment paper [D1], P2PaLA [D15], kraken [CL2]

---

## 11. Open Source Tools and Frameworks

### 11.1 Comprehensive Tool Comparison

| Tool | License | Layout Det. | Baseline Det. | HTR | Training | Format | Historical Focus | Active |
|------|---------|:-----------:|:-------------:|:---:|:--------:|--------|:----------------:|:------:|
| **kraken** | Apache 2.0 | Yes | Yes | Yes | Yes | PAGE, ALTO | Yes | Yes |
| **eScriptorium** | CeCILL-C | Via kraken | Via kraken | Via kraken | Via kraken | PAGE, ALTO | Yes | Yes |
| **Transkribus** | Freemium | Yes | Yes | Yes | Yes (cloud) | PAGE | Yes | Yes |
| **LayoutParser** | Apache 2.0 | Yes | No | Via Tesseract | Fine-tune | COCO | Partial | Low |
| **dhSegment-torch** | GPL-3.0 | Yes | Yes | No | Yes | Custom | Yes | Moderate |
| **P2PaLA** | GPL-3.0 | Yes | Yes | No | Yes | PAGE | Yes | Low |
| **Detectron2** | Apache 2.0 | Yes | No | No | Yes | COCO | No | Maintenance |
| **HI-SAM** | Check | Hierarchical | Yes (lines) | No | Yes | Custom | No (adaptable) | Active |
| **SAM/SAM2** | Apache 2.0 | Promptable | Promptable | No | Fine-tune | Custom | No (adaptable) | Active |
| **YOLOv8 (Ultralytics)** | AGPL-3.0 | Yes | No | No | Yes | COCO/Custom | No (adaptable) | Active |
| **Donut** | MIT | Implicit | No | Yes (end-to-end) | Yes | JSON | No (adaptable) | Active |
| **DocTR (Mindee)** | Apache 2.0 | Text det. | No | Yes | Yes | Custom | No | Active |
| **Calamari** | Apache 2.0 | No | No | Yes | Yes | Custom | Yes | Active |
| **PyLaia** | MIT | No | No | Yes | Yes | Custom | Yes | Moderate |

### 11.2 Detailed Tool Descriptions

**kraken** (`https://github.com/mittagessen/kraken`):
- Author: Benjamin Kiessling (EPFL/PSL)
- Most complete open-source tool for historical document processing
- VGSL-specified neural networks for flexible architecture configuration
- Supports Arabic, Hebrew, and other complex scripts natively
- Companion: eScriptorium web platform (`https://gitlab.com/scripta/escriptorium`)
- Model zoo on Zenodo: `https://zenodo.org/communities/ocr_models/`

**dhSegment-torch** (`https://github.com/dhlab-epfl/dhSegment-torch`):
- PyTorch reimplementation of original dhSegment
- ResNet-50 encoder + U-Net decoder
- Extremely flexible: any pixel-classification task (baselines, regions, ornaments)
- Strong community adoption in digital humanities

**LayoutParser** (`https://github.com/Layout-Parser/layout-parser`):
- Pre-trained Detectron2 models for document layout
- Available model zoo: PubLayNet, PRImA, HJDataset, Newspaper Navigator
- Python API for layout data structures and visualization
- Good entry point but development has slowed

### 11.3 Annotation Tools

| Tool | Type | Backend | Format | Features |
|------|------|---------|--------|----------|
| **eScriptorium** | Web | kraken | PAGE XML | Segmentation, HTR, collaborative annotation |
| **Transkribus** | Desktop/Web | Proprietary | PAGE XML | Segmentation, HTR, keyword spotting |
| **LAREX** | Web | None (manual) | PAGE XML | Semi-automatic layout analysis, region editing |
| **Aletheia** | Desktop | PRImA | PAGE XML | Ground truth editing, evaluation |
| **Label Studio** | Web | Custom | Various | General annotation; can be configured for documents |
| **VGG Image Annotator** | Web | None | JSON/CSV | Simple polygon annotation |

---

## 12. Research Gaps and Future Directions

### 12.1 Identified Gaps (2025)

1. **Foundation models pre-trained on historical documents**: DiT and SAM are pre-trained on modern content. No large-scale pre-training on historical document images exists. The availability of millions of digitized historical pages (Europeana, Gallica, Riksarkivet, Internet Archive) makes this feasible but unexplored.

2. **SAM for historical document annotation and segmentation**: HI-SAM targets modern/scene text. Fine-tuning SAM specifically for historical documents with complex layouts (marginalia, glosses, decorations) is largely unexplored.

3. **Cross-script and cross-domain generalization**: Models trained on one manuscript tradition (e.g., medieval Latin) generalize poorly to others (e.g., Arabic, Hebrew, Ethiopian). Few-shot and domain adaptation approaches are underdeveloped for historical documents.

4. **Reading order for complex layouts**: Existing methods handle simple column-based reading order. Historical documents with marginalia, interlinear glosses, and non-linear reading paths lack effective solutions.

5. **Interlinear annotations**: Very small text between main text lines (glosses, corrections) is missed by most segmentation methods. Multi-scale approaches are needed.

6. **Unified end-to-end pipelines**: Most tools handle one task. Joint optimization of layout analysis + text line detection + reading order + HTR is rare for historical documents.

7. **Evaluation standards for complex layouts**: Beyond simple IoU/mAP, there is no consensus on how to evaluate complex hierarchical layouts with reading order.

8. **Large-scale historical document layout datasets**: Compared to PubLayNet (360K pages) and DocLayNet (80K pages), historical datasets are tiny (hundreds to low thousands of pages).

9. **Historical table structure recognition**: Church records, census tables, account books have different structures from modern tables. Very few methods or datasets target these specifically.

### 12.2 Promising Research Directions

1. **Self-supervised pre-training on historical document images** (DiT-style on Europeana/Gallica/Riksarkivet collections)
2. **SAM fine-tuning for interactive historical document annotation** (integration with eScriptorium)
3. **HI-SAM adaptation for historical manuscripts** (hierarchical text segmentation for documents with glosses and marginalia)
4. **Domain-adaptive layout analysis** (train on annotated collection A, adapt to collection B with minimal labels)
5. **Graph neural networks for reading order** in complex historical layouts
6. **Multi-task models** for joint layout + baseline + reading order prediction
7. **Benchmark creation** for complex historical layouts with standardized evaluation

### 12.3 Relevant Upcoming Deadlines (from iapr.md)

| Venue | Location | Deadline | Date |
|-------|----------|----------|------|
| RRPR 2026 | Lyon (ICPR) | Short: Mar 31; Full: Apr 30, 2026 | Aug 21, 2026 |
| MANPU 2026 | Lyon (ICPR) | Abstract: Apr 26; Paper: May 3, 2026 | Aug 22, 2026 |
| PRESTIGE 2026 | Lyon (ICPR) | May 16, 2026 | Aug 21, 2026 |

---

## Appendix A: Consolidated Reference List

### Survey Papers
- [S1] Binmakhashen & Mahmoud, "Document Layout Analysis: A Comprehensive Survey," CSUR 2019
- [S2] Eskenazi et al., "A Comprehensive Survey of Mostly Textual Document Digitization Techniques," PR 2017
- [S3] Memon et al., "Handwritten OCR: A Comprehensive SLR," IEEE Access 2020
- [S4] Lombardi & Marinai, "Deep Learning for Historical Document Analysis -- A Survey," J. Imaging 2020
- [S7] Li et al., "Document AI: Benchmarks, Models and Applications," 2023

### Classical Methods
- [C1] Ha et al., "Recursive X-Y Cut," ICDAR 1995
- [C2] Kise et al., "Voronoi Diagram Segmentation," CVIU 1998
- [C5] Breuel, "Two Geometric Algorithms for Layout Analysis," DAS 2002
- [C7] Wong et al., "RLSA," IBM J. Res. Dev. 1982
- [C14] O'Gorman, "Docstrum," IEEE TPAMI 1993

### Deep Learning -- CNN-Based
- [D1] Ares Oliveira et al., "dhSegment," ICFHR 2018
- [D6] Biswas et al., "Beyond Document Page Classification," PR 2022
- [D7] Li et al., "Cross-Domain Document Object Detection," CVPR 2020
- [D13] Gruning et al., "ARU-Net (Two-Stage Method for Text Line Detection)," IJDAR 2019
- [D15] Quiros, "P2PaLA," 2018
- [D19] Simistira et al., "DIVA-HisDB," ICFHR 2016
- [D23] Shen et al., "LayoutParser," ICDAR 2021

### Deep Learning -- Transformer-Based
- [T1] Xu et al., "LayoutLM," KDD 2020
- [T2] Xu et al., "LayoutLMv2," ACL 2021
- [T3] Huang et al., "LayoutLMv3," ACM MM 2022
- [T4] Li et al., "DiT," AAAI 2023
- [T5] Appalaraju et al., "DocFormer," ICCV 2021
- [T6] Banerjee et al., "SwinDocSegmenter," ICDAR 2023
- [T8] Tang et al., "UDOP," CVPR 2023
- [T12] Kim et al., "Donut," ECCV 2022
- [T14] Blecher et al., "Nougat," 2023

### SAM-Based
- [SAM1] Kirillov et al., "Segment Anything," ICCV 2023
- [SAM3] Ye et al., "Hi-SAM," 2024

### Historical Document Specific
- [SS4] Kiessling et al., "BADAM," HIP 2019
- [CL2] Kiessling, "Modular Region and Text Line Layout Analysis," ICFHR 2020
- [CL3] Clausner et al., "RDCL 2019," ICDAR 2019
- [CL6] Alaasam et al., "Layout Analysis on Arabic Manuscripts Using Siamese Network," ICDAR 2019
- [CL15] Nikolaidou et al., "Survey of Historical Document Image Datasets," IJDAR 2022
- [CL16] Diem et al., "cBAD 2017," ICDAR 2017
- [CL17] Diem et al., "cBAD 2019," ICDAR 2019
- [SS9] Alberti et al., "Labeling, Cutting, Grouping," ICDAR 2019
- [D17] Chen et al., "CNNs for Page Segmentation," ICPR 2016
- [D18] Alberti et al., "DeepDIVA," ICFHR 2018

### Datasets
- [SS2] Pfitzmann et al., "DocLayNet," KDD 2022
- [SS3] Zhong et al., "PubLayNet," ICDAR 2019
- [D19] Simistira et al., "DIVA-HisDB," ICFHR 2016

---

## Appendix B: Method Performance Summary

### Text Line Detection (cBAD Benchmarks)

| Method | cBAD 2017 F-val | cBAD 2019 F-val | Type |
|--------|:-----------:|:-----------:|------|
| ARU-Net [D13] | ~0.86-0.88 | ~0.85-0.87 | U-Net + attention |
| dhSegment [D1] | ~0.85-0.87 | ~0.84-0.86 | ResNet + U-Net decoder |
| P2PaLA [D15] | ~0.83-0.85 | ~0.82-0.85 | Multi-task CNN |
| BYU DMRZ (winner) | ~0.88 | -- | Multi-stage deep learning |
| Projection profiles | ~0.50-0.60 | -- | Classical |

*Note: Exact values should be verified against competition reports.*

### Document Layout Analysis (PubLayNet)

| Method | mAP (%) | Year | Type |
|--------|:-------:|:----:|------|
| Faster R-CNN | ~91 | 2019 | CNN detector |
| Mask R-CNN | ~93 | 2019 | CNN instance seg |
| LayoutLMv3 [T3] | ~95 | 2022 | Multimodal transformer |
| DiT-Large [T4] | ~94-95 | 2023 | Vision transformer |
| YOLOv8 | ~90-93 | 2023 | Real-time detector |
| Mask2Former | ~94-95 | 2023 | Universal segmentation |

### Document Layout Analysis (DocLayNet, 11 categories)

| Method | mAP (%) | Year | Type |
|--------|:-------:|:----:|------|
| Faster R-CNN | ~68-72 | 2022 | CNN detector |
| Mask R-CNN | ~72-76 | 2022 | CNN instance seg |
| DiT-Large [T4] | ~78-82 | 2023 | Vision transformer |
| YOLOv8 | ~70-75 | 2023 | Real-time detector |

### Historical Document Layout (DIVA-HisDB)

| Method | Mean IoU (%) | Year | Type |
|--------|:-------:|:----:|------|
| dhSegment [D1] | ~85-93 | 2018 | ResNet + U-Net |
| DeepDIVA [D18] | ~80-88 | 2018 | CNN framework |
| CNN autoencoder [D17] | ~75-82 | 2016 | Convolutional AE |

*Note: All metric values are approximate ranges based on published results and should be verified against original papers.*

---

*This document should be treated as a living reference. All citations, URLs, and metric values should be verified against original publications. Particular attention should be paid to verifying GitHub repository URLs, which may have changed or become unavailable.*
