# Datasets & Open-Source Tools for Historical Document Layout Analysis

> **⚠️ Historical reference.** Content migrated to `library/topics/` per the
> research-resource-collection design (`docs/superpowers/specs/2026-05-11-research-resource-collection-design.md`).
> This file is preserved for provenance and may be out of date. For current
> entries, see the relevant topic folder under `library/`. Banner added M1, 2026-05-12.

**Compiled:** March 2026
**Context:** Postdoc research at LTU -- Focus Areas 1 (Text Line Detection) & 2 (Layout Analysis)
**Note:** This document is compiled from knowledge through early 2025. All URLs should be verified before citing. Items marked [VERIFY] need confirmation of current status.

---

## Table of Contents

1. [Historical Document Datasets](#1-historical-document-datasets)
2. [Modern/General Document Datasets (Transfer Learning)](#2-moderngeneral-document-datasets)
3. [Table Detection & Structure Datasets](#3-table-detection--structure-datasets)
4. [Open-Source Tools](#4-open-source-tools)
5. [ICDAR Competition Results & Benchmarks](#5-icdar-competition-results--benchmarks)
6. [Summary Comparison Tables](#6-summary-comparison-tables)

---

## 1. Historical Document Datasets

### 1.1 cBAD -- Complex Baseline Detection Dataset

| Field | Details |
|-------|---------|
| **Full name** | Complex Baseline Detection Dataset |
| **URL** | `https://zenodo.org/record/1491441` (cBAD-2017); `https://zenodo.org/record/3374805` (cBAD-2019) [VERIFY] |
| **Size** | cBAD-2017: ~2,036 pages from 9 different archives/collections; cBAD-2019: ~3,000+ pages, expanded corpus |
| **Annotation types** | Baseline polylines in PAGE XML format; simple and complex track annotations |
| **Document types** | Historical handwritten manuscripts spanning multiple centuries and styles -- medieval codices, early modern administrative documents, church records, personal correspondence |
| **Languages/scripts** | Primarily Latin script (German, French, English, Italian), with some Hebrew |
| **Year released** | 2017 (cBAD-2017), 2019 (cBAD-2019) |
| **Associated competition** | ICDAR 2017 Competition on Baseline Detection (cBAD), ICDAR 2019 Competition on Baseline Detection |
| **Notes** | Two tracks: Simple (mostly horizontal baselines) and Complex (curved, multi-column, degraded). The definitive benchmark for baseline detection in historical documents. Contributed by multiple archives including Austrian National Library, Bozen State Archive, and others. |

### 1.2 READ-BAD -- READ Baseline Detection Dataset

| Field | Details |
|-------|---------|
| **Full name** | Recognition and Enrichment of Archival Documents -- Baseline Detection Dataset |
| **URL** | `https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme` (evaluation tools); dataset via Zenodo or Transkribus platform [VERIFY] |
| **Size** | ~2,036 pages (overlaps significantly with cBAD-2017 as it was the training data source) |
| **Annotation types** | Baselines as polylines, text region polygons, in PAGE XML format |
| **Document types** | Historical handwritten documents from the READ project partner archives |
| **Languages/scripts** | Latin-script European languages |
| **Year released** | 2017 |
| **Associated competition** | ICDAR 2017 cBAD (READ-BAD was effectively the dataset used) |
| **Notes** | Produced as part of the EU Horizon 2020 READ project. Includes the baseline evaluation scheme/metrics (P-val, R-val, F-val) that became the standard for baseline detection evaluation. |

### 1.3 DIVA-HisDB

| Field | Details |
|-------|---------|
| **Full name** | DIVA Historical Document Database |
| **URL** | `https://diuf.unifr.ch/main/hisdoc/diva-hisdoc` [VERIFY] |
| **Size** | 150 annotated pages from 3 medieval manuscripts (CSG18, CSG863, CB55), with 50 pages each |
| **Annotation types** | Pixel-level segmentation masks: main text body, decorations, comments/glosses, background. Also text line segmentation ground truth. |
| **Document types** | Medieval manuscripts from the Abbey Library of Saint Gall and Cologny Foundation |
| **Languages/scripts** | Latin, medieval script |
| **Year released** | 2016 |
| **Associated competition** | ICDAR 2017 Competition on Layout Analysis for Challenging Medieval Manuscripts (used DIVA-HisDB) |
| **Notes** | Very precisely annotated at pixel level. Three complexity levels across the manuscripts. Created by the DIVA group at University of Fribourg (Marcus Liwicki, now at LTU, was part of this group). Key paper: Simistira et al., "DIVA-HisDB: A Precisely Annotated Large Dataset of Challenging Medieval Manuscripts" (2016). |

### 1.4 HisDoc / HisDoc-GT

| Field | Details |
|-------|---------|
| **Full name** | Historical Document Ground Truth Dataset |
| **URL** | University of Fribourg DIVA group website [VERIFY exact URL] |
| **Size** | Smaller than DIVA-HisDB; several dozen pages |
| **Annotation types** | Pixel-level layout segmentation, text/non-text classification |
| **Document types** | Medieval manuscripts |
| **Languages/scripts** | Latin |
| **Year released** | ~2013-2014 (predecessor to DIVA-HisDB) |
| **Associated competition** | None directly |
| **Notes** | Precursor to DIVA-HisDB. Less commonly used now that DIVA-HisDB exists. |

### 1.5 Europeana Newspapers Dataset

| Field | Details |
|-------|---------|
| **Full name** | Europeana Newspapers Project Dataset |
| **URL** | `https://www.europeana.eu/` (portal); dataset distributed through national library partners [VERIFY direct download link] |
| **Size** | ~12,000+ annotated pages from 12 national and regional libraries; full digitized collection is millions of pages |
| **Annotation types** | Article-level segmentation, text block regions, text lines in ALTO XML format |
| **Document types** | Historical newspapers (18th-20th century) |
| **Languages/scripts** | Multiple European languages: German, French, Dutch, Finnish, Estonian, Latvian, and others |
| **Year released** | 2012-2015 (project period) |
| **Associated competition** | No formal competition; used in various research evaluations |
| **Notes** | Ground truth created as part of EU-funded Europeana Newspapers project. Annotations in ALTO XML (standard for library digitization). Useful for newspaper layout analysis and article segmentation. The ENP dataset specifically with refined GT is sometimes referenced separately. |

### 1.6 BADAM -- Baseline Detection in Arabic-script Manuscripts

| Field | Details |
|-------|---------|
| **Full name** | Baseline Detection in Arabic-script Manuscripts |
| **URL** | `https://zenodo.org/record/3274427` [VERIFY] |
| **Size** | ~400 pages of Arabic-script manuscripts |
| **Annotation types** | Baselines as polylines in PAGE XML; right-to-left text direction annotated |
| **Document types** | Arabic-script historical manuscripts (Arabic, Persian, Ottoman Turkish) |
| **Languages/scripts** | Arabic script (Arabic, Persian, Ottoman Turkish) |
| **Year released** | 2019 |
| **Associated competition** | Presented at ICDAR 2019 |
| **Notes** | Key paper: Kiessling et al., "BADAM: A Public Dataset for Baseline Detection in Arabic-script Manuscripts" (2019). Addresses the gap in non-Latin historical document datasets. Arabic script presents unique challenges: right-to-left direction, connected script, diacritics above/below baseline. Created by Benjamin Kiessling (kraken developer). |

### 1.7 BaDLAD -- Bangla Document Layout Analysis Dataset

| Field | Details |
|-------|---------|
| **Full name** | Bangla Document Layout Analysis Dataset |
| **URL** | `https://github.com/anishathalye/badlad` or via associated paper [VERIFY] |
| **Size** | ~33,695 annotated document images |
| **Annotation types** | Bounding boxes for layout regions: text, paragraph, image, table, list |
| **Document types** | Bangla (Bengali) printed documents -- textbooks, newspapers, magazines, government forms |
| **Languages/scripts** | Bangla (Bengali) script |
| **Year released** | 2023 |
| **Associated competition** | DL Sprint 2.0 competition |
| **Notes** | One of the few large-scale document layout datasets for a South Asian script. Annotations in COCO format. Useful for evaluating cross-script transfer of layout models. Not specifically historical but includes diverse document types. |

### 1.8 HJDataset -- Historical Japanese Document Layout

| Field | Details |
|-------|---------|
| **Full name** | Historical Japanese Document Layout Analysis Dataset |
| **URL** | `https://dell-research-harvard.github.io/HJDataset/` [VERIFY]; also available via LayoutParser model zoo |
| **Size** | ~250 pages of historical Japanese documents with ~4,000+ annotated regions |
| **Annotation types** | Bounding boxes for layout regions: main text, heading, page number, figure, caption, table, running header |
| **Document types** | Historical Japanese books and periodicals (Meiji to early Showa era, ~1868-1945) |
| **Languages/scripts** | Japanese (vertical text layout, mixed kanji/kana) |
| **Year released** | 2021 |
| **Associated competition** | None |
| **Notes** | Created by the Harvard DELL group. Annotations in COCO format. Includes pre-trained Detectron2 models via LayoutParser. Japanese vertical layout is challenging for layout analysis systems designed for horizontal text. |

### 1.9 HORAE -- Medieval Books of Hours

| Field | Details |
|-------|---------|
| **Full name** | HORAE: Heures, Oraisons, Analyses, Etudes |
| **URL** | `https://github.com/oriflamms/HORAE` or project site [VERIFY] |
| **Size** | Several hundred pages from Books of Hours manuscripts |
| **Annotation types** | Text regions, decorations, miniatures, borders, historiated initials; PAGE XML and/or custom format |
| **Document types** | Medieval Books of Hours (illuminated devotional manuscripts, 13th-16th century) |
| **Languages/scripts** | Latin, with some vernacular French |
| **Year released** | ~2019-2021 |
| **Associated competition** | None |
| **Notes** | Joint project between EPFL DHLAB and IRHT (Institut de Recherche et d'Histoire des Textes, CNRS). Targets richly decorated manuscripts where layout analysis must handle miniatures, decorated borders, and complex text-image relationships. Related to the broader Horae project for studying Books of Hours at scale. |

### 1.10 Pinkas Dataset

| Field | Details |
|-------|---------|
| **Full name** | Pinkas Historical Hebrew Manuscript Dataset |
| **URL** | Bar-Ilan University [VERIFY exact URL]; may be available on request |
| **Size** | Several hundred pages of Hebrew manuscripts |
| **Annotation types** | Text line annotations, baselines |
| **Document types** | Historical Hebrew manuscripts (community record books -- "Pinkasim") |
| **Languages/scripts** | Hebrew script (right-to-left) |
| **Year released** | ~2019-2020 |
| **Associated competition** | None |
| **Notes** | Addresses Hebrew historical manuscripts which have right-to-left text, variable layout, and often poor preservation. Created by researchers at Bar-Ilan University. Relatively small dataset. Hebrew script shares some challenges with Arabic (RTL, connected writing) but has distinct characteristics. |

### 1.11 IAM Handwriting Database

| Field | Details |
|-------|---------|
| **Full name** | IAM Handwriting Database |
| **URL** | `https://fki.tic.heia-fr.ch/databases/iam-handwriting-database` |
| **Size** | 1,539 pages of handwritten English text by 657 writers; 13,353 text lines; 115,320 words |
| **Annotation types** | Word-level and line-level bounding boxes with transcriptions; sentence-level segmentation |
| **Document types** | Modern handwritten English text on forms (not historical, but widely used benchmark) |
| **Languages/scripts** | English, Latin script |
| **Year released** | 1999 (first version), updated through ~2005 |
| **Associated competition** | Used in many ICDAR competitions for HTR benchmarking |
| **Notes** | The most widely used handwriting recognition benchmark. Not historical, but essential as a baseline. Writers copied text from the LOB corpus. Requires registration to download. Extensively used for HTR model development and evaluation. Created at the University of Bern (now HEIA-FR). |

### 1.12 ICDAR Competition Datasets for Page Segmentation

#### ICDAR 2017

| Field | Details |
|-------|---------|
| **Competitions** | cBAD-2017 (baseline detection), DIVA-HisDB competition (layout segmentation of medieval manuscripts), Page Object Detection |
| **Datasets** | cBAD-2017 (see 1.1), DIVA-HisDB (see 1.3), POD-2017 |
| **Notes** | The 2017 cycle established cBAD as the definitive baseline detection benchmark |

#### ICDAR 2019

| Field | Details |
|-------|---------|
| **Competitions** | cBAD-2019 (expanded baseline detection), Recognition of Documents with Complex Layouts (RDCL-2019), Historical Document Reading |
| **Datasets** | cBAD-2019 (see 1.1), RDCL dataset from PRImA, various HTR datasets |
| **Notes** | RDCL-2019 used PRImA-style evaluation on documents with complex layouts. Organized by Antonacopoulos et al. |

#### ICDAR 2021

| Field | Details |
|-------|---------|
| **Competitions** | Competition on Historical Document Layout Analysis (HisDoc), Competition on Document Layout Analysis |
| **Notes** | Held in Lausanne. Continued historical document analysis tracks. |

#### ICDAR 2023

| Field | Details |
|-------|---------|
| **Competitions** | Competition on Hierarchical Text Detection and Recognition, Competition on Robust Layout Segmentation in Corporate Documents, Competition on Document Layout Analysis |
| **Datasets** | HierText (hierarchical text dataset from Google), DocLayNet-based evaluation |
| **Notes** | Held in San Jose. Shift toward hierarchical understanding and diverse document types. Foundation model approaches emerged in submissions. |

### 1.13 Swedish National Archive (Riksarkivet) Datasets

| Field | Details |
|-------|---------|
| **Organization** | Riksarkivet (Swedish National Archive) |
| **URL** | `https://riksarkivet.se/` ; digital collections at `https://sok.riksarkivet.se/` [VERIFY] |
| **Known datasets/projects** | Church records (kyrkoboker), census records (folkrakningar), estate inventories (bouppteckningar) |
| **Annotation status** | The Riksarkivet has large-scale digitization projects; some annotated datasets have been produced for internal use and research collaborations. The Handwritten Text Recognition project (HTR for Swedish historical documents) has produced training data. |
| **Languages/scripts** | Swedish, Latin (church records), Gothic script, Kurrent |
| **Notes** | The Riksarkivet has collaborated with Transkribus and other tools for HTR of church records. They have internally developed tools (Htr-pipeline) and may have released some datasets. The "Arkiv Digital" platform also provides access to Swedish archival images. Key contact point for LTU-relevant Swedish historical document data. No widely-known publicly released benchmark dataset as of early 2025, but datasets may have been released through research collaborations. Also look for: the Riksarkivet GitHub (`https://github.com/Riksarkivet`) [VERIFY]. |

### 1.14 Additional Notable Historical Document Datasets

#### Cser (Csernak) / Bozen Dataset
- Part of cBAD corpus; historical administrative documents from Bozen State Archive
- Annotations: baselines in PAGE XML

#### George Washington Dataset
- ~20 pages of George Washington's handwritten letters
- Word-level annotations with transcriptions
- Classic benchmark for keyword spotting and word recognition
- URL: `https://fki.tic.heia-fr.ch/databases/washington-database` [VERIFY]

#### Bentham Papers
- Handwritten manuscripts of Jeremy Bentham
- Used in Transkribus and HTR research
- Text line and transcription annotations

#### RIMES Dataset
- French handwritten letters
- ~12,000 pages with word/line annotations and transcriptions
- Competition dataset for French HTR

#### ICFHR 2016 Handwritten Keyword Spotting Competition Dataset
- Concentio and Botany datasets
- Historical manuscripts with word-level annotations

---

## 2. Modern/General Document Datasets (Useful for Pre-training & Transfer)

### 2.1 PubLayNet

| Field | Details |
|-------|---------|
| **Full name** | PubLayNet: Largest Dataset Ever for Document Layout Analysis |
| **URL** | `https://github.com/ibm-aur-nlp/PubLayNet` ; data on IBM Cloud Object Storage |
| **Size** | ~360,000 document page images with ~1.1 million annotated regions |
| **Annotation types** | Bounding boxes and polygons in COCO format; 5 categories: text, title, list, table, figure |
| **Document types** | Biomedical research articles from PubMed Central |
| **Languages/scripts** | English |
| **Year released** | 2019 |
| **Associated competition** | Used in ICDAR 2021/2023 competitions as a benchmark |
| **Notes** | Auto-generated annotations by matching PDF parsing with OCR output. Largest document layout dataset. Has been the de facto benchmark for modern document layout detection. Pre-trained models widely available (Detectron2, MMDetection, etc.). Key paper: Zhong et al., "PubLayNet: Largest Dataset Ever for Document Layout Analysis" (2019). |

### 2.2 DocLayNet

| Field | Details |
|-------|---------|
| **Full name** | DocLayNet: A Large Human-Annotated Dataset for Document Layout Analysis |
| **URL** | `https://github.com/DS4SD/DocLayNet` ; data on Hugging Face and IBM cloud |
| **Size** | ~80,863 document page images |
| **Annotation types** | Bounding boxes in COCO format; 11 categories: caption, footnote, formula, list-item, page-footer, page-header, picture, section-header, table, text, title |
| **Document types** | Diverse: financial reports, scientific articles, patents, government documents, manuals, laws/regulations |
| **Languages/scripts** | English, German, French, Japanese (multi-lingual) |
| **Year released** | 2022 |
| **Associated competition** | ICDAR 2023 Competition on Robust Layout Segmentation |
| **Notes** | Human-annotated (unlike PubLayNet's auto-generation). More categories and document diversity than PubLayNet. Includes DocLayNet-v1.1 with refinements. Key paper: Pfitzmann et al. (2022). IBM Research. Better for training models that need to generalize across document types. |

### 2.3 PRImA Dataset

| Field | Details |
|-------|---------|
| **Full name** | PRImA Document Layout Analysis Dataset |
| **URL** | `https://www.primaresearch.org/datasets/` |
| **Size** | ~500 pages across multiple sub-datasets (contemporary magazines, technical articles, historical documents) |
| **Annotation types** | Detailed PAGE XML: text regions (with reading order), image regions, separator regions, table regions, etc. Very fine-grained region typing. |
| **Document types** | Mixed: contemporary magazines, technical articles, some historical documents |
| **Languages/scripts** | English primarily |
| **Year released** | 2009 (original), updated versions through 2019 |
| **Associated competition** | ICDAR page segmentation competitions (2009, 2013, 2017, 2019 -- RDCL) |
| **Notes** | Created by Apostolos Antonacopoulos' group at University of Salford. Defined the PAGE XML format which became the de facto standard for document layout annotation. The PRImA evaluation tools and metrics are widely used. The dataset itself is modest in size but significant for its detailed annotations and its role in establishing evaluation methodology. |

### 2.4 DocBank

| Field | Details |
|-------|---------|
| **Full name** | DocBank: A Benchmark Dataset for Document Layout Analysis |
| **URL** | `https://github.com/doc-analysis/DocBank` |
| **Size** | 500,000 document pages |
| **Annotation types** | Token-level annotations with 12 categories: abstract, author, caption, date, equation, figure, footer, list, paragraph, reference, section, table, title |
| **Document types** | Scientific papers from arXiv |
| **Languages/scripts** | English primarily |
| **Year released** | 2020 |
| **Associated competition** | None directly |
| **Notes** | Unique in providing token-level (word-level) layout labels aligned with text content. Generated automatically from LaTeX source. Useful for training multimodal models (text + layout). Key paper: Li et al., "DocBank: A Benchmark Dataset for Document Layout Analysis" (2020). |

### 2.5 IIT-CDIP (Tobacco Documents)

| Field | Details |
|-------|---------|
| **Full name** | IIT-CDIP Test Collection (Complex Document Information Processing) |
| **Size** | ~11 million document images |
| **Annotation types** | Document classification labels (memo, letter, form, etc.) |
| **Document types** | Tobacco industry documents (legal/corporate) |
| **Year released** | ~2006 |
| **Notes** | Primarily used for large-scale pre-training (DiT, LayoutLM used this). Not annotated for layout at fine-grained level but massive scale makes it valuable for self-supervised pre-training. |

---

## 3. Table Detection & Structure Datasets

### 3.1 TableBank

| Field | Details |
|-------|---------|
| **Full name** | TableBank: A Benchmark Dataset for Table Detection and Recognition |
| **URL** | `https://github.com/doc-analysis/TableBank` |
| **Size** | 417,234 document images with table annotations (145K from Word, 253K from LaTeX) |
| **Annotation types** | Table bounding boxes (detection); table structure not annotated |
| **Document types** | Scientific papers and business documents |
| **Languages/scripts** | English |
| **Year released** | 2019 |
| **Notes** | Auto-generated annotations from Word/LaTeX source. Large scale but detection only (no structure recognition). Key paper: Li et al. (2019). |

### 3.2 PubTables-1M

| Field | Details |
|-------|---------|
| **Full name** | PubTables-1M: Towards comprehensive table extraction from unstructured documents |
| **URL** | `https://github.com/microsoft/table-transformer` ; data on Hugging Face |
| **Size** | ~948,000 tables with structure annotations; ~575,000 for table detection |
| **Annotation types** | Table detection (bounding boxes), table structure recognition (rows, columns, spanning cells), functional analysis (header, data) |
| **Document types** | Scientific articles from PubMed Central |
| **Languages/scripts** | English |
| **Year released** | 2022 |
| **Notes** | Microsoft Research. Currently the largest and most detailed table dataset. Includes the DETR-based Table Transformer models. Key paper: Smock et al., "PubTables-1M" (2022). |

### 3.3 ICDAR Table Datasets

| Dataset | Year | Type |
|---------|------|------|
| ICDAR 2013 Table Competition | 2013 | Table detection and structure recognition in PDFs |
| ICDAR 2019 cTDaR | 2019 | Competition on Table Detection and Recognition; modern and historical tracks |
| ICDAR 2021 Table Detection | 2021 | Continued evaluation |
| SciTSR | 2019 | Scientific Table Structure Recognition, ~15K tables |
| FinTabNet | 2020 | Financial table detection/structure, ~113K tables |

### 3.4 Historical Table Datasets

| Field | Details |
|-------|---------|
| **ICDAR 2019 cTDaR Historical Track** | Historical tables from archives; includes handwritten and printed tabular structures |
| **Swedish Church Records** | Riksarkivet has tabular church records (birth/death/marriage); no standardized public dataset but research groups have created annotations [VERIFY] |
| **GloSAT Historical Weather Tables** | Historical weather observation tables; niche but relevant to historical table analysis |
| **Notes** | This is an identified gap: very few large-scale annotated datasets for tables in historical documents. Church records, census tables, and accounting ledgers are major target types. |

---

## 4. Open-Source Tools

### 4.1 kraken

| Field | Details |
|-------|---------|
| **Name** | kraken |
| **GitHub URL** | `https://github.com/mittagessen/kraken` |
| **Method/architecture** | VGSL-specified neural networks; typically ResNet or U-Net variants for segmentation; LSTM/Transformer for recognition. Baseline detection uses a learned superpixel approach with neural network backbone. |
| **Programming language** | Python (PyTorch backend) |
| **License** | Apache 2.0 |
| **Maintenance status** | Actively maintained (frequent commits through 2024-2025) [VERIFY latest] |
| **Key features** | Baseline detection and text line polygon extraction; layout region segmentation; HTR with configurable architectures; reads/writes PAGE XML and ALTO XML; CLI + Python API; fine-tuning pipeline; right-to-left script support; model zoo on Zenodo |
| **Supported tasks** | Text line detection (baseline + polygon), layout segmentation, handwritten/printed text recognition |
| **Notes** | Created by Benjamin Kiessling (EPFL/PSL). Purpose-built for historical documents. The most mature fully open-source tool for historical document processing. Backend for eScriptorium. Supports training on custom PAGE XML data. Model zoo: `https://zenodo.org/communities/ocr_models/` |

### 4.2 Transkribus (and open-source components)

| Field | Details |
|-------|---------|
| **Name** | Transkribus |
| **URL** | `https://transkribus.eu/` (platform); open components below |
| **Open-source components** | |
| - **PyLaia** | `https://github.com/jpuigcerver/PyLaia` -- LSTM-based HTR engine, Apache 2.0 |
| - **P2PaLA** | `https://github.com/lquirosd/P2PaLA` -- Region and baseline segmentation, GPL-3.0 |
| - **TranskribusBaseLineEvaluationScheme** | `https://github.com/Transkribus/TranskribusBaseLineEvaluationScheme` -- cBAD evaluation metrics |
| - **PAGE XML tools** | Various open-source PAGE XML parsers and converters |
| **Method/architecture** | Baseline detection: neural network (P2PaLA-derived); HTR: LSTM sequence-to-sequence (PyLaia) and newer transformer models; layout: CNN-based region detection |
| **Programming language** | Java (platform), Python (PyLaia, P2PaLA) |
| **License** | Platform: Freemium/proprietary (credit-based); components vary (see above) |
| **Maintenance status** | Platform actively maintained by READ-COOP; PyLaia moderately maintained; P2PaLA low maintenance |
| **Key features** | Full pipeline: layout analysis, baseline detection, HTR, keyword spotting; large user community; many pre-trained models; cloud-based processing; collaborative annotation |
| **Supported tasks** | Baseline detection, layout segmentation, HTR, keyword spotting, writer identification |
| **Notes** | Largest user base for historical HTR. Risk: lock-in to proprietary platform and credit-based pricing. For research, kraken/eScriptorium offers more flexibility and reproducibility. |

### 4.3 LayoutParser

| Field | Details |
|-------|---------|
| **Name** | LayoutParser |
| **GitHub URL** | `https://github.com/Layout-Parser/layout-parser` |
| **Method/architecture** | Wrapper around Detectron2; uses Faster R-CNN and Mask R-CNN for layout region detection; also supports PaddleDetection backend |
| **Programming language** | Python |
| **License** | Apache 2.0 |
| **Maintenance status** | Low -- development slowed significantly after 2022; last major updates ~2022 [VERIFY]; core functionality still works but may have dependency issues with newer library versions |
| **Key features** | Pre-trained models for PubLayNet, PRImA, HJDataset, newspaper layouts; unified API for multiple detection backends; OCR integration (Tesseract, Google Cloud Vision); layout data structures and visualization; model zoo |
| **Supported tasks** | Document layout detection (bounding boxes and masks), OCR integration, layout visualization |
| **Notes** | Key paper: Shen et al., "LayoutParser: A Unified Toolkit for Deep Learning Based Document Image Analysis" (2021). Good starting point but showing its age. The model zoo and pre-trained weights remain valuable. Harvard DELL group. |

### 4.4 dhSegment / dhSegment-torch (v2)

| Field | Details |
|-------|---------|
| **Name** | dhSegment-torch (dhSegment v2) |
| **GitHub URL** | `https://github.com/dhlab-epfl/dhSegment-torch` (PyTorch version); original TensorFlow: `https://github.com/dhlab-epfl/dhSegment` |
| **Method/architecture** | Encoder-decoder semantic segmentation. Pretrained ResNet-50 encoder + U-Net-style decoder with skip connections. Pixel-level classification. |
| **Programming language** | Python (PyTorch for v2, TensorFlow 1.x for v1) |
| **License** | GPL-3.0 |
| **Maintenance status** | Moderate -- dhSegment-torch has had updates through 2023-2024 [VERIFY]; original TensorFlow version is legacy |
| **Key features** | Extremely flexible pixel-level segmentation; pretrained encoder for fast convergence on small datasets; configurable for any pixel-labeling task (baselines, regions, ornaments, degradation); well-documented |
| **Supported tasks** | Baseline detection, layout region segmentation, ornament detection, text/non-text classification, any pixel-level classification task |
| **Notes** | Key paper: Ares Oliveira et al., "dhSegment: A deep learning approach to historical document processing" (2018). EPFL DHLAB. One of the most influential tools for historical document analysis. Simple to train and adapt. The PyTorch version (dhSegment-torch) is the recommended one. |

### 4.5 ARU-Net

| Field | Details |
|-------|---------|
| **Name** | ARU-Net (Attention Residual U-Net) |
| **GitHub URL** | `https://github.com/TobiasGruworking/ARU-Net` [VERIFY -- may be unavailable or moved] |
| **Method/architecture** | U-Net with residual connections and attention gates; two-stage: (1) predict baseline pixels with ARU-Net, (2) superpixel clustering for baseline instance separation |
| **Programming language** | Python (TensorFlow) |
| **License** | [VERIFY] |
| **Maintenance status** | Low -- research code, not actively maintained; last updates ~2019 |
| **Key features** | Designed specifically for baseline detection in historical documents; handles complex/curved baselines; attention mechanism focuses on relevant features |
| **Supported tasks** | Baseline detection (primary), text line segmentation |
| **Notes** | Key paper: Gruning et al., "A Two-Stage Method for Text Line Detection in Historical Documents" (2019, IJDAR). Top performer on cBAD-2017. The architecture ideas (residual connections + attention in U-Net) have been widely adopted. Code may be difficult to use due to older TensorFlow version. |

### 4.6 HI-SAM

| Field | Details |
|-------|---------|
| **Name** | HI-SAM (Hierarchical Interactive Segment Anything Model) |
| **GitHub URL** | `https://github.com/ymy-k/Hi-SAM` |
| **Method/architecture** | Adapts Meta's SAM with a hierarchical mask decoder for multi-level text segmentation: stroke, word, text line, paragraph levels. Can do zero-shot and prompted segmentation. |
| **Programming language** | Python (PyTorch) |
| **License** | [VERIFY on repo] |
| **Maintenance status** | Active -- published 2024, recent updates [VERIFY] |
| **Key features** | Hierarchical text segmentation at multiple granularities; interactive (point/box prompts); builds on SAM foundation model; zero-shot capability |
| **Supported tasks** | Text line detection, word segmentation, paragraph segmentation, stroke-level segmentation |
| **Notes** | Key paper: Ye et al., "Hi-SAM: Marrying Segment Anything Model for Hierarchical Text Segmentation" (2024). Primarily demonstrated on modern/printed text -- adaptation to historical handwritten documents is an open research question. Promising for interactive annotation workflows. |

### 4.7 DocTR (Mindee)

| Field | Details |
|-------|---------|
| **Name** | docTR (Document Text Recognition) |
| **GitHub URL** | `https://github.com/mindee/doctr` |
| **Method/architecture** | End-to-end OCR: text detection (DBNet or LinkNet) + text recognition (CRNN, SAR, ViTSTR, or MASTER); also supports FAST for detection |
| **Programming language** | Python (PyTorch and TensorFlow backends) |
| **License** | Apache 2.0 |
| **Maintenance status** | Actively maintained (regular releases through 2024-2025) [VERIFY] |
| **Key features** | End-to-end OCR pipeline; multiple detection and recognition architectures; easy-to-use API; multi-language support; export to various formats; GPU-accelerated |
| **Supported tasks** | Text detection, text recognition, end-to-end OCR |
| **Notes** | Primarily designed for modern documents (invoices, receipts, forms). Architectures are applicable to historical documents with fine-tuning. Good code quality and documentation. Not specifically designed for layout analysis beyond text detection. |

### 4.8 Detectron2 (for Document Analysis)

| Field | Details |
|-------|---------|
| **Name** | Detectron2 |
| **GitHub URL** | `https://github.com/facebookresearch/detectron2` |
| **Method/architecture** | Object detection and segmentation framework: Faster R-CNN, Mask R-CNN, RetinaNet, panoptic segmentation, etc. |
| **Programming language** | Python (PyTorch) |
| **License** | Apache 2.0 |
| **Maintenance status** | Maintenance mode -- Meta has shifted focus to newer frameworks; still functional and widely used; last major feature updates ~2022 [VERIFY] |
| **Key features** | Modular object detection framework; extensive model zoo; backbone for LayoutParser and many document analysis papers; supports instance segmentation, semantic segmentation, panoptic segmentation |
| **Supported tasks** | Object detection, instance segmentation (applicable to layout region detection, table detection, figure detection) |
| **Notes** | Not document-specific but the most common backbone for document layout research. Fine-tuned models for PubLayNet, DocLayNet, PRImA are available through LayoutParser and other sources. Being gradually replaced by newer frameworks but pre-trained models remain valuable. |

### 4.9 YOLO Variants for Documents

| Field | Details |
|-------|---------|
| **Name** | YOLO variants (YOLOv5, YOLOv7, YOLOv8, YOLOv9, YOLO11) |
| **GitHub URLs** | `https://github.com/ultralytics/ultralytics` (YOLOv8/YOLO11), `https://github.com/ultralytics/yolov5` (YOLOv5) |
| **Method/architecture** | Single-stage object detection; YOLOv8-seg adds instance segmentation; anchor-free detection heads in recent versions |
| **Programming language** | Python (PyTorch) |
| **License** | AGPL-3.0 (Ultralytics); some variants have other licenses |
| **Maintenance status** | Very actively maintained (Ultralytics) |
| **Key features** | Fast inference, easy training/fine-tuning, good out-of-box performance, export to various deployment formats (ONNX, TensorRT, CoreML) |
| **Supported tasks** | Object detection (layout region detection), instance segmentation (YOLOv8-seg) |
| **Document-specific work** | Several papers apply YOLO to document layout: Biswas et al. (YOLOv5 for historical documents); DocLayNet benchmarks include YOLO; YOLOv8 fine-tuned on DocLayNet achieves competitive results |
| **Notes** | AGPL-3.0 license may be restrictive for some use cases. Bounding box detection is less suitable than polygon segmentation for complex historical layouts. YOLOv8-seg instance segmentation variant partially addresses this. Very fast inference makes it suitable for large-scale processing. |

### 4.10 eScriptorium

| Field | Details |
|-------|---------|
| **Name** | eScriptorium |
| **GitLab URL** | `https://gitlab.com/scripta/escriptorium` |
| **Method/architecture** | Web application built on Django; uses kraken as backend for segmentation and OCR |
| **Programming language** | Python (Django), JavaScript (frontend) |
| **License** | CeCILL-C (similar to LGPL) |
| **Maintenance status** | Actively maintained (SCRIPTA / PSL Paris) [VERIFY latest] |
| **Key features** | Web-based annotation interface for document images; manual and automatic segmentation; HTR via kraken; collaborative annotation; project management; import/export PAGE XML and ALTO; multi-user support |
| **Supported tasks** | Document image annotation, layout segmentation, baseline detection, HTR (all via kraken backend) |
| **Notes** | The recommended frontend for kraken. Developed by the SCRIPTA project at PSL (Paris Sciences & Lettres). Suitable as an annotation and production platform. Can be self-hosted. Docker deployment available. |

### 4.11 OCR-D

| Field | Details |
|-------|---------|
| **Name** | OCR-D (OCR Development) |
| **GitHub URL** | `https://github.com/OCR-D` (organization with many repositories) |
| **Method/architecture** | Modular framework with standardized interfaces; individual processors for binarization, deskewing, segmentation, OCR, post-correction |
| **Programming language** | Python |
| **License** | Apache 2.0 (most components) |
| **Maintenance status** | Actively maintained (DFG-funded German project) |
| **Key features** | Modular OCR pipeline for historical documents; standardized METS/PAGE XML workflow; wraps many tools (Tesseract, Calamari, kraken) as processors; workflow management; evaluation tools |
| **Supported tasks** | Full OCR pipeline: preprocessing, layout analysis, text recognition, post-correction |
| **Notes** | German national initiative for OCR of historical printed documents. Focused on interoperability and reproducibility. Extensive documentation. Many processors available as individual modules. Very relevant for building production pipelines. Primary focus on German historical printed texts but architecture is general. |

### 4.12 Calamari OCR

| Field | Details |
|-------|---------|
| **Name** | Calamari OCR |
| **GitHub URL** | `https://github.com/Calamari-OCR/calamari` |
| **Method/architecture** | Line-level OCR using deep CNN + LSTM with CTC loss; supports voting from multiple models |
| **Programming language** | Python (TensorFlow) |
| **License** | Apache 2.0 |
| **Maintenance status** | Moderate -- updates through 2023 [VERIFY]; Calamari2 was in development |
| **Key features** | Designed for historical document OCR; model voting (ensemble) for improved accuracy; cross-fold training; confidence scoring; supports various CNN+LSTM architectures |
| **Supported tasks** | Text line recognition (OCR), not layout analysis |
| **Notes** | Created by Christoph Wick at FAU Erlangen. Requires pre-segmented text line images as input. Often paired with kraken or other segmentation tools. Good for historical printed documents. Integrated into OCR-D framework. |

### 4.13 Tesseract

| Field | Details |
|-------|---------|
| **Name** | Tesseract OCR |
| **GitHub URL** | `https://github.com/tesseract-ocr/tesseract` |
| **Method/architecture** | Layout analysis: legacy connected component analysis + rule-based segmentation; OCR: LSTM-based recognition (Tesseract 4/5) |
| **Programming language** | C++ (with Python wrappers: pytesseract) |
| **License** | Apache 2.0 |
| **Maintenance status** | Maintained but development has slowed; Tesseract 5.x is current |
| **Key features** | 100+ language models; built-in page segmentation (13 PSM modes); widely deployed; ALTO and hOCR output; trainable |
| **Supported tasks** | Page segmentation, text recognition |
| **Layout analysis capabilities** | Basic page segmentation modes (PSM): single block, single column, single line, automatic, sparse text, etc. The built-in layout analysis is rule-based and works reasonably for clean printed documents but struggles with complex historical layouts. Can be combined with external layout analysis tools for better results. |
| **Notes** | The most widely deployed OCR engine. Layout analysis is its weakest point for complex documents. Best used with external segmentation (e.g., from kraken, Detectron2) feeding cropped regions to Tesseract for recognition. |

### 4.14 SAM-based Document Analysis Tools

| Field | Details |
|-------|---------|
| **SAM (Segment Anything)** | `https://github.com/facebookresearch/segment-anything` -- Apache 2.0; foundation model for promptable segmentation |
| **SAM 2** | `https://github.com/facebookresearch/sam2` -- Apache 2.0; video and image segmentation; improved architecture |
| **HI-SAM** | See 4.6 above -- hierarchical text segmentation |
| **DocSAM** | Research project exploring SAM fine-tuning for document layout [VERIFY if public repo exists]; presented at workshops 2023-2024 |
| **Grounded-SAM** | `https://github.com/IDEA-Research/Grounded-Segment-Anything` -- combines Grounding DINO (text-prompted object detection) with SAM; can be prompted with text like "text region" or "table" for zero-shot document segmentation |
| **Notes** | SAM-based document analysis is an active and rapidly evolving area. Key advantage: interactive segmentation could dramatically reduce annotation cost for historical documents. Key challenge: SAM is trained on natural images and requires fine-tuning or careful prompting for document images. |

### 4.15 Swedish National Archive Tools

| Field | Details |
|-------|---------|
| **Organization** | Riksarkivet (Swedish National Archive) |
| **GitHub** | `https://github.com/Riksarkivet` [VERIFY] |
| **Known tools/projects** | HTR pipeline for Swedish church records; may include custom layout analysis models; integration with Transkribus |
| **Notes** | The Riksarkivet has been involved in large-scale digitization and HTR projects. They have collaborated with the Transkribus team and may have released tools/models for Swedish historical document processing. Specific open-source tools or models should be verified. The "Digital Research Infrastructure for the Arts and Humanities" (DARIAH) Sweden node may also have relevant resources. |

### 4.16 Additional Notable Tools

#### P2PaLA
| Field | Details |
|-------|---------|
| **GitHub URL** | `https://github.com/lquirosd/P2PaLA` |
| **Method** | CNN-based pixel-to-PAGE layout analysis; produces PAGE XML output directly |
| **License** | GPL-3.0 |
| **Status** | Low maintenance; functionality partly absorbed into Transkribus |
| **Notes** | Created by Lorenzo Quiros. One of the first tools to directly output PAGE XML from neural segmentation. |

#### DIVA-DIA (Document Image Analysis framework)
| Field | Details |
|-------|---------|
| **GitHub URL** | `https://github.com/DIVA-DIA` (organization) [VERIFY] |
| **Notes** | Framework and tools from the DIVA group at University of Fribourg for document image analysis research. Includes evaluation tools and processing pipelines. |

#### Leptonica / Olena
- Leptonica: C library for image processing used by Tesseract; includes page segmentation functions
- Olena/SCRIBO: Document image analysis toolkit (mostly historical/inactive)

#### doc2x / Nougat / Marker
- Modern PDF-to-structured-text tools using vision-language models
- Not specifically for historical documents but represent the frontier of document understanding

#### Surya OCR
| Field | Details |
|-------|---------|
| **GitHub URL** | `https://github.com/VikParuchuri/surya` |
| **Method** | Transformer-based text detection and recognition; line detection + OCR |
| **License** | GPL-3.0 |
| **Status** | Actively maintained (2024-2025) [VERIFY] |
| **Notes** | Newer tool gaining attention; supports 90+ languages; fast inference. Primarily modern documents but architecture applicable to historical. |

---

## 5. ICDAR Competition Results & Benchmarks

### 5.1 cBAD 2017 (ICDAR 2017 -- Baseline Detection)

| Rank | Method | F-val (Simple) | F-val (Complex) |
|------|--------|:-:|:-:|
| 1 | DMRZ (BYU) | ~0.97 | ~0.86 |
| 2 | IRISA | ~0.96 | ~0.84 |
| 3 | UPVLC (P2PaLA-based) | ~0.94 | ~0.82 |
| - | ARU-Net (post-competition) | ~0.97 | ~0.87 |
| - | dhSegment (post-competition) | ~0.96 | ~0.84 |

**Key findings:**
- Deep learning methods vastly outperformed classical approaches
- Two-stage methods (pixel prediction + clustering/post-processing) were dominant
- Simple track: near-solved; Complex track: significant room for improvement
- Metric: P-val/R-val/F-val based on tolerance-based baseline matching

### 5.2 cBAD 2019 (ICDAR 2019 -- Baseline Detection)

| Rank | Method | F-val |
|------|--------|:-:|
| 1 | BYU (DMRZ improved) | ~0.88 |
| 2 | UPVLC | ~0.86 |
| 3 | Several methods | ~0.83-0.85 |

**Key findings:**
- Expanded dataset with more diverse manuscripts
- Top methods used multi-scale U-Net or encoder-decoder architectures
- Post-processing (baseline refinement, splitting/merging) was critical
- Gap between simple and complex tracks remained

### 5.3 ICDAR 2019 -- RDCL (Recognition of Documents with Complex Layouts)

- Organized by PRImA group (Antonacopoulos et al.)
- Evaluated region segmentation and classification
- Top methods used Mask R-CNN variants
- PAGE XML evaluation framework

### 5.4 ICDAR 2021 (Lausanne)

- Historical Document Layout Analysis competitions continued
- Trend toward transformer-enhanced methods
- DiT and related pre-trained models began appearing in submissions

### 5.5 ICDAR 2023 (San Jose)

**Competition on Hierarchical Text Detection and Recognition:**
- Used HierText dataset (Google)
- Evaluated word, line, paragraph detection simultaneously
- Top methods used transformer-based architectures

**Competition on Robust Layout Segmentation:**
- Based on DocLayNet
- Top methods: DiT-based, Mask2Former, YOLOv8
- mAP scores: best methods achieved ~0.75-0.80 on 11-class DocLayNet

**General trends:**
- Foundation model fine-tuning becoming standard
- Multi-task and hierarchical approaches gaining popularity
- Gap between modern and historical document performance persists

### 5.6 Key Benchmarks and Leaderboards

| Benchmark | Metric | Best Known Result | Method |
|-----------|--------|:-:|--------|
| **PubLayNet** (val) | mAP@0.50 | ~0.97 | DiT-Large fine-tuned |
| **PubLayNet** (val) | mAP@0.50:0.95 | ~0.93-0.95 | DiT-Large, Mask2Former |
| **DocLayNet** | mAP@0.50:0.95 | ~0.76-0.80 | DiT, RT-DETR variants |
| **cBAD 2017 Simple** | F-val | ~0.97 | ARU-Net, DMRZ |
| **cBAD 2017 Complex** | F-val | ~0.87 | ARU-Net |
| **cBAD 2019** | F-val | ~0.88 | DMRZ improved |
| **DIVA-HisDB** | Mean IoU | ~0.85+ | dhSegment variants |
| **TableBank** | F1 | ~0.97 | DETR-based |
| **PubTables-1M** (detection) | mAP | ~0.99 | Table Transformer |

**Note:** Exact numbers should be verified against official competition proceedings and papers. Results change with new publications.

### 5.7 Papers With Code Leaderboards

The most up-to-date benchmarks are maintained on Papers With Code:
- Document Layout Analysis: `https://paperswithcode.com/task/document-layout-analysis`
- Table Detection: `https://paperswithcode.com/task/table-detection`
- Text Line Segmentation: `https://paperswithcode.com/task/text-line-segmentation`

---

## 6. Summary Comparison Tables

### 6.1 Historical Document Datasets -- Comparison

| Dataset | Size | Annotations | Script/Language | Historical Period | Format | Free Access |
|---------|------|-------------|-----------------|-------------------|--------|:-:|
| **cBAD 2017** | ~2,000 pages | Baselines | Latin (multi) | Medieval-modern | PAGE XML | Yes (Zenodo) |
| **cBAD 2019** | ~3,000 pages | Baselines + regions | Latin (multi) | Medieval-modern | PAGE XML | Yes |
| **READ-BAD** | ~2,000 pages | Baselines | Latin (European) | Various | PAGE XML | Yes |
| **DIVA-HisDB** | 150 pages | Pixel masks (4 classes) | Latin | Medieval | Custom masks | Yes |
| **HisDoc-GT** | ~50 pages | Pixel masks | Latin | Medieval | Custom | Yes |
| **Europeana** | ~12,000 pages | Regions, lines | European (multi) | 18th-20th c. | ALTO XML | Varies |
| **BADAM** | ~400 pages | Baselines | Arabic script | Various | PAGE XML | Yes (Zenodo) |
| **BaDLAD** | ~33,700 images | Bounding boxes (5 classes) | Bangla | Modern | COCO JSON | Yes |
| **HJDataset** | ~250 pages | Bounding boxes (7 classes) | Japanese | Meiji-Showa | COCO JSON | Yes |
| **HORAE** | ~hundreds of pages | Regions, decorations | Latin/French | Medieval | PAGE XML | Yes [VERIFY] |
| **Pinkas** | ~hundreds of pages | Text lines | Hebrew | Various | Custom | On request |
| **IAM** | 1,539 pages | Words, lines, transcriptions | English | Modern | Custom | Registration |

### 6.2 Modern Document Datasets -- Comparison

| Dataset | Size | Categories | Annotation | Source | Format |
|---------|------|:-:|------------|--------|--------|
| **PubLayNet** | 360K | 5 | Auto-generated | PubMed Central | COCO JSON |
| **DocLayNet** | 80K | 11 | Human | Diverse corporate | COCO JSON |
| **PRImA** | 500 | Detailed | Human | Mixed | PAGE XML |
| **DocBank** | 500K | 12 | Auto (LaTeX) | arXiv | Token-level |
| **IIT-CDIP** | 11M | Classification | Auto | Tobacco docs | Various |

### 6.3 Tool Comparison Matrix

| Tool | License | Baseline Det. | Layout Seg. | HTR/OCR | Training | Input/Output Format | Active Dev. | Historical Focus |
|------|---------|:-:|:-:|:-:|:-:|--------|:-:|:-:|
| **kraken** | Apache 2.0 | Yes | Yes | Yes | Yes | PAGE, ALTO | High | Yes |
| **eScriptorium** | CeCILL-C | Via kraken | Via kraken | Via kraken | Via kraken | PAGE, ALTO | High | Yes |
| **Transkribus** | Freemium | Yes | Yes | Yes | Yes (cloud) | PAGE | High | Yes |
| **dhSegment-torch** | GPL-3.0 | Yes | Yes | No | Yes | Custom | Moderate | Yes |
| **ARU-Net** | [VERIFY] | Yes | No | No | Yes | Custom | Low | Yes |
| **HI-SAM** | [VERIFY] | Yes (lines) | Hierarchical | No | Yes | Custom | Moderate | No (modern) |
| **DocTR** | Apache 2.0 | Yes (text) | No | Yes | Yes | Custom | High | No |
| **LayoutParser** | Apache 2.0 | No | Yes | Via Tesseract | Fine-tune | COCO | Low | Partial |
| **Detectron2** | Apache 2.0 | No | Yes (general) | No | Yes | COCO | Maintenance | No |
| **YOLOv8** | AGPL-3.0 | No | Yes (seg) | No | Yes | COCO, custom | High | No |
| **OCR-D** | Apache 2.0 | Via modules | Via modules | Via modules | Via modules | METS/PAGE | High | Yes (printed) |
| **Calamari** | Apache 2.0 | No | No | Yes | Yes | Images+GT | Moderate | Yes |
| **Tesseract** | Apache 2.0 | Basic | Basic | Yes | Yes | hOCR, ALTO | Moderate | No |
| **P2PaLA** | GPL-3.0 | Yes | Yes | No | Yes | PAGE | Low | Yes |
| **Surya** | GPL-3.0 | Yes | Yes | Yes | No [VERIFY] | Custom | High | No |

### 6.4 Recommended Tool Combinations for Historical Document Processing

**Research pipeline (maximum flexibility):**
1. **Segmentation:** kraken or dhSegment-torch for baseline detection + layout
2. **Recognition:** kraken (built-in) or Calamari
3. **Annotation:** eScriptorium
4. **Evaluation:** cBAD evaluation tools + custom metrics

**Production pipeline (robustness):**
1. **Segmentation:** kraken
2. **Recognition:** kraken
3. **Platform:** eScriptorium
4. **Format:** PAGE XML throughout

**Modern-to-historical transfer pipeline:**
1. **Pre-train:** DiT or Detectron2/Mask R-CNN on PubLayNet/DocLayNet
2. **Fine-tune:** On historical dataset (cBAD, DIVA-HisDB, custom)
3. **Evaluate:** cBAD metrics + DIVA-HisDB IoU

**Experimental/cutting-edge:**
1. **Foundation model:** SAM/SAM2 or HI-SAM
2. **Fine-tune:** On historical documents
3. **Interactive annotation:** SAM prompts via eScriptorium integration (future work)

---

## Appendix: URLs Quick Reference

### Datasets
| Dataset | URL |
|---------|-----|
| cBAD 2017 | `https://zenodo.org/record/1491441` |
| cBAD 2019 | `https://zenodo.org/record/3374805` [VERIFY] |
| DIVA-HisDB | `https://diuf.unifr.ch/main/hisdoc/diva-hisdoc` |
| BADAM | `https://zenodo.org/record/3274427` [VERIFY] |
| IAM | `https://fki.tic.heia-fr.ch/databases/iam-handwriting-database` |
| PubLayNet | `https://github.com/ibm-aur-nlp/PubLayNet` |
| DocLayNet | `https://github.com/DS4SD/DocLayNet` |
| PRImA | `https://www.primaresearch.org/datasets/` |
| DocBank | `https://github.com/doc-analysis/DocBank` |
| TableBank | `https://github.com/doc-analysis/TableBank` |
| PubTables-1M | `https://github.com/microsoft/table-transformer` |
| HJDataset | `https://dell-research-harvard.github.io/HJDataset/` |
| BaDLAD | `https://github.com/anishathalye/badlad` [VERIFY] |

### Tools
| Tool | URL |
|------|-----|
| kraken | `https://github.com/mittagessen/kraken` |
| eScriptorium | `https://gitlab.com/scripta/escriptorium` |
| dhSegment-torch | `https://github.com/dhlab-epfl/dhSegment-torch` |
| LayoutParser | `https://github.com/Layout-Parser/layout-parser` |
| Detectron2 | `https://github.com/facebookresearch/detectron2` |
| HI-SAM | `https://github.com/ymy-k/Hi-SAM` |
| DocTR | `https://github.com/mindee/doctr` |
| YOLOv8/YOLO11 | `https://github.com/ultralytics/ultralytics` |
| OCR-D | `https://github.com/OCR-D` |
| Calamari | `https://github.com/Calamari-OCR/calamari` |
| Tesseract | `https://github.com/tesseract-ocr/tesseract` |
| SAM | `https://github.com/facebookresearch/segment-anything` |
| SAM 2 | `https://github.com/facebookresearch/sam2` |
| P2PaLA | `https://github.com/lquirosd/P2PaLA` |
| PyLaia | `https://github.com/jpuigcerver/PyLaia` |
| Surya | `https://github.com/VikParuchuri/surya` |
| Grounded-SAM | `https://github.com/IDEA-Research/Grounded-Segment-Anything` |

---

*This document was compiled from knowledge through early 2025. All URLs marked [VERIFY] and benchmark numbers should be confirmed against current sources. Web search was not available during compilation -- a verification pass with live web access is recommended.*
