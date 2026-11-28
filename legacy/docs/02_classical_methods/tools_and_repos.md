# Tools, Repositories, and Software for Classical Document Image Analysis

> **⚠️ Historical reference.** Content migrated to `library/topics/` per the
> research-resource-collection design (`docs/superpowers/specs/2026-05-11-research-resource-collection-design.md`).
> This file is preserved for provenance and may be out of date. For current
> entries, see the relevant topic folder under `library/`. Banner added M1, 2026-05-12.

**Scope:** Pre-deep learning era tools (up to ~2015) for document layout analysis, text line segmentation, and related tasks. Some tools have evolved beyond this era but are included for their foundational classical components.

**Last updated:** 2026-04-05

---

## Table of Contents

1. [OCRopus / OCRopy](#1-ocropus--ocropy)
2. [Tesseract v3 (Legacy Engine)](#2-tesseract-v3-legacy-engine)
3. [GAMERA](#3-gamera)
4. [Olena / SCRIBO](#4-olena--scribo)
5. [Leptonica](#5-leptonica)
6. [ScanTailor](#6-scantailor)
7. [PRImA Tools](#7-prima-tools)
8. [DIVA Tools](#8-diva-tools-university-of-fribourg)
9. [Matlab Implementations](#9-matlab-implementations)
10. [Other Notable Tools](#10-other-notable-tools)
11. [Summary Comparison Table](#summary-comparison-table)

---

## 1. OCRopus / OCRopy

### Description

OCRopus is an open-source document analysis and OCR system with a highly modular, command-line-driven architecture. The project went through several naming iterations: it started as OCRopus (with a top-level driver and build scripts), then became commonly known as ocropus, and the Python-only subset of tools was released as **ocropy**. Later versions (OCRopus 3 and 4) moved to PyTorch-based deep learning, but the classical components -- binarization, page segmentation, and whitespace-based layout analysis -- remain relevant to pre-DL research.

### Developer / Institution

- **Thomas Breuel** (DFKI Kaiserslautern, later Google)
- Originally funded by Google as part of the Google Book Search project

### Key Features

- **Modular pipeline:** Binarization (`ocropus-nlbin`), page segmentation (`ocropus-gpageseg`), and text line recognition (`ocropus-rpred`) are separate command-line tools
- **Binarization:** Non-local means-based adaptive binarization producing both binary and normalized grayscale outputs
- **Page segmentation (gpageseg):** Uses morphological operations to detect text regions, followed by a maximal whitespace rectangle algorithm to find column separators (vertical whitespace with high aspect ratio adjacent to character-sized connected components). Parameters include `maxcolseps` (max column separators, default 3) and `csminheight` (min column height)
- **Text line extraction:** After column detection, horizontal smearing groups text into line regions; connected component analysis refines line boundaries
- **Text recognition:** Bidirectional 1D LSTM with CTC loss (from version 1.0 onward, Nov 2014). Default model: 48 inputs, 200 hidden nodes, 249 outputs. Line normalization is critical for LSTM performance

### Layout Analysis Capabilities

- Column detection via whitespace rectangle analysis
- Text line segmentation via morphological smearing and connected component grouping
- Works best on single-column or simple multi-column layouts
- Struggles with complex historical layouts (marginal notes, mixed content, non-rectangular regions)

### Language / Platform

- **Language:** Python 2.7 (ocropy), with some C extensions
- **Platform:** Linux (primary), macOS; limited Windows support
- **Dependencies:** NumPy, SciPy, PIL/Pillow, matplotlib

### License

Apache License 2.0

### Status

- **ocropy (Python 2):** Archived. Repository moved to `ocropus-archive/DUP-ocropy`. No longer maintained.
- **OCRopus 3/4:** Rewritten in modern PyTorch. Active but focused on deep learning approaches.
- The classical layout analysis components are frozen in the archived ocropy codebase.

### URLs

- Archived repository: https://github.com/ocropus-archive/DUP-ocropy (formerly `tmbdev/ocropy`)
- OCRopus project page: https://ocropus.github.io/
- Page segmentation wiki: https://github.com/ocropus/ocropy/wiki/Page-Segmentation
- Wikipedia: https://en.wikipedia.org/wiki/OCRopus

---

## 2. Tesseract v3 (Legacy Engine)

### Description

Tesseract is one of the most widely used open-source OCR engines. Originally developed at Hewlett-Packard Labs (1985-1994), it was released as open source in 2005 and maintained by Google from 2006 onward. **Tesseract v3** (up to 3.05) represents the "legacy" engine with classical layout analysis and character-level recognition. Version 4 introduced an LSTM-based recognizer, but the legacy layout analysis engine remains available and is still used.

### Developer / Institution

- **Ray Smith** (HP Labs, then Google)
- HP Labs (original development, 1985-1994)
- Google (maintenance and development, 2006-present)

### Key Features

- **Page Segmentation Modes (PSM):** 11 modes (from v3.21 onward) controlling how the engine interprets page structure:
  - PSM 0: Orientation and script detection (OSD) only
  - PSM 1: Automatic page segmentation with OSD
  - PSM 2: Automatic segmentation, no OSD or OCR
  - PSM 3: Fully automatic segmentation (default)
  - PSM 4: Single column of variable-size text
  - PSM 5: Single uniform block of vertically aligned text
  - PSM 6: Single uniform block of text
  - PSM 7: Single text line
  - PSM 8: Single word
  - PSM 9: Single word in a circle
  - PSM 10: Single character
- **Hybrid layout analysis (v3):** Combines bottom-up and top-down approaches. Described in Ray Smith, "Hybrid Page Layout Analysis via Tab-Stop Detection" (ICDAR 2009):
  1. Connected component analysis extracts "blobs"
  2. Blobs are grouped into lines based on spacing
  3. Tab-stop detection finds column boundaries
  4. Top-down column analysis using tab stops
  5. Cross-column and non-rectangular region detection
- **Textord module:** Text ordering and line finding. `TextordPage()` handles text line detection and word segmentation within identified blocks.
- **Block finding:** The `SegmentPage` function (in `pagesegmain.cpp`) divides the page into blocks of uniform text linespacing and image regions.

### Layout Analysis Capabilities

- Automatic detection of text blocks, columns, images, and separators
- Tab-stop-based column detection handles irregular columns
- Connected component analysis for character and word grouping
- Skew detection and correction
- Orientation and script detection (OSD)
- Works reasonably well on modern printed documents; limited performance on complex historical layouts

### Language / Platform

- **Language:** C++ (core), with wrappers for Python (pytesseract), Java, C#, and others
- **Platform:** Cross-platform (Linux, macOS, Windows)
- **Dependencies:** Leptonica (required)

### License

Apache License 2.0

### Status

- **v3.x:** No longer maintained (last release: 3.05.02, June 2018). Legacy engine still accessible in v4/v5 via `--oem 0` flag.
- **v4/v5:** Actively maintained. LSTM-based recognizer is default, but legacy layout analysis engine is still used.

### URLs

- GitHub: https://github.com/tesseract-ocr/tesseract
- Documentation: https://tesseract-ocr.github.io/tessdoc/
- Layout analysis tutorial (DAS 2016): https://tesseract-ocr.github.io/docs/das_tutorial2016/5LayoutAnalysis.pdf
- Ray Smith's paper: https://research.google.com/pubs/archive/33418.pdf

---

## 3. GAMERA

### Description

GAMERA is a toolkit for building domain-specific structured document recognition applications. It is not a packaged OCR system but a framework that provides reusable components for document image analysis workflows. Originally developed for optical music recognition (OMR), it has been applied to historical document analysis, handwriting recognition, and other structured document tasks. Its design philosophy emphasizes enabling domain experts (e.g., musicologists, librarians) with limited programming experience to build custom recognition systems.

### Developer / Institution

- **Michael Droettboom, Karl MacMillan, Ichiro Fujinaga** (Digital Knowledge Center, Johns Hopkins University, 2001)
- Currently maintained by **Christoph Dalitz** (Niederrhein University of Applied Sciences, Germany, since 2008)

### Key Features

- **Plugin architecture:** Extensible via C++ or Python plugins and toolkits
- **Classification:** k-Nearest Neighbor (kNN) classifier enhanced with a genetic algorithm for feature selection; also supports heuristic classifiers and template-based matching
- **Connected component analysis:** Core segmentation method -- extracts individual symbols via CC analysis before classification
- **Addons:**
  - **OCR4Gamera:** OCR toolkit addon for text recognition
  - **MusicStaves:** Staff line detection and removal for music recognition
  - **border_removal, page_segmentation** plugins for layout tasks
- **Interactive GUI:** Classifier training interface for domain experts
- **Workflow components:** Preprocessing, layout analysis, symbol segmentation, classification, and structural analysis

### Layout Analysis Capabilities

- Page segmentation based on connected component analysis and spatial grouping
- Region classification and labeling
- Staff line detection/removal (for music documents)
- Modular -- users can build custom layout analysis pipelines combining built-in algorithms with plugins
- Best suited for structured documents with repeating patterns (e.g., music scores, forms, tables)

### Language / Platform

- **Language:** Python (interface and scripting) + C++ (performance-critical components)
- **Platform:** Cross-platform (Linux, macOS, Windows)
- **Gamera 4:** Python 3 support
- **Gamera 3:** Python 2 only (deprecated)

### License

GNU General Public License v2 (or later). Documentation under Creative Commons Attribution-Share Alike.

### Status

- **Gamera 4:** Available for Python 3, maintained on GitHub. Bug reports and pull requests accepted.
- **Gamera 3:** Deprecated (Python 2 only).
- Low activity but still functional. Last significant updates focused on Python 3 compatibility.

### URLs

- Homepage: https://gamera.informatik.hsnr.de/
- Gamera 4 (Python 3): https://github.com/hsnr-gamera/gamera-4
- Gamera 3 (deprecated): https://github.com/hsnr-gamera/gamera-3
- Overview documentation: https://gamera.informatik.hsnr.de/docs/gamera-docs/overview.html
- OCR4Gamera addon: https://gamera.informatik.hsnr.de/addons/ocr4gamera/
- Original paper (Python Workshop 2002): https://legacy.python.org/workshops/2002-02/papers/04/index.htm

---

## 4. Olena / SCRIBO

### Description

Olena is a generic and efficient image processing platform built on the Generic Programming (GP) paradigm in C++. SCRIBO is an optional module within Olena specifically designed for Document Image Analysis. It provides preprocessing filters, text detection, page segmentation, and document reconstruction (export to XML, PDF, or HTML). The framework is composed of reusable software components that can be integrated into third-party projects or used to build standalone applications.

### Developer / Institution

- **LRDE** (Laboratoire de Recherche et Developpement de l'EPITA), Paris, France
- Key contributors: Guillaume Lazzara, Thierry Geraud, Roland Levillain

### Key Features

- **Generic programming design:** Algorithms are written generically, supporting multiple image types without code duplication
- **SCRIBO module capabilities:**
  - Preprocessing and binarization (Sauvola-based and other methods)
  - Text detection and text line extraction
  - Page segmentation into text, image, and separator regions
  - Document reconstruction with output to XML, PDF, or HTML
  - Historical document layout analysis (specific demo and functionality)
- **Mathematical morphology:** Extensive morphological operations built into the Olena platform
- **Reusable components:** Can be used as a library within larger OCR pipelines

### Layout Analysis Capabilities

- Text region detection using connected component analysis and morphological filtering
- Separator detection (horizontal and vertical lines)
- Page segmentation into logical regions
- Specific support for historical document layout analysis
- Binarization algorithms suited for degraded documents
- Used by OCR-D project for binarization (`ocrd_olena`) and by Indic-OCR for layout analysis

### Language / Platform

- **Language:** C++ (modern, template-heavy)
- **Platform:** Linux (primary); compilation requires a C++ compiler with good template support
- **Dependencies:** Standard C++ build tools (autotools/CMake)

### License

GNU General Public License (GPL)

### Status

- **Olena 2.1:** Released July 8, 2014 -- the last official release from LRDE
- **Largely unmaintained** by the original developers
- **Active forks:**
  - OCR-D fork with patches: https://github.com/OCR-D/olena
  - Indic-OCR fork: https://github.com/indic-ocr/olena
  - `ocrd_olena` wrapper for OCR-D workflows: https://github.com/OCR-D/ocrd_olena

### URLs

- Official site: https://olena.lrde.epita.fr/
- LRDE wiki: https://www.lrde.epita.fr/wiki/Olena
- OCR-D fork: https://github.com/OCR-D/olena
- SCRIBO paper (ICDAR 2011): https://www.lrde.epita.fr/wiki/Publications/lazzara.11.icdar
- Historical document layout demo: https://olena.lrde.epita.fr/demos/historical_document_layout_analysis.php

---

## 5. Leptonica

### Description

Leptonica is a comprehensive open-source C library for image processing and image analysis, developed by Dan Bloomberg. It is broadly useful for general imaging tasks but has particular strength in document image analysis. Leptonica is a critical dependency of Tesseract OCR -- it provides the underlying image processing operations that Tesseract uses for binarization, skew detection, and page segmentation.

### Developer / Institution

- **Dan S. Bloomberg** (formerly at Xerox PARC, then Google)
- Personal project maintained since the early 2000s

### Key Features

- **Binary morphology:** Highly efficient rasterop-based implementation. Supports erosion, dilation, opening, closing, hit-miss transforms. Packed binary representation (32-bit words) for speed.
- **Grayscale and color morphology:** Full suite of morphological operations on multi-channel images
- **Skew detection and correction:** Multiple algorithms for measuring and correcting document skew, including projection-based and differential methods
- **Adaptive binarization:** Background normalization and adaptive thresholding for degraded documents
- **Page segmentation:** Morphology-based identification of text and image regions, with intermediate visualization steps
- **Connected component analysis:** Extraction and analysis of connected components, including size filtering, bounding box computation, and spatial analysis
- **Image I/O:** Support for multiple formats (PNG, JPEG, TIFF, BMP, PNM, GIF, WebP, JP2)
- **Affine transforms:** Rotation, scaling, shearing for image correction
- **Run-length encoding:** Efficient binary morphology via run-length representation

### Layout Analysis Capabilities

- Page segmentation showing identification of text and image regions via morphological operations
- Skew detection accurate to ~0.1 degrees
- Background normalization to handle uneven illumination
- Connected component filtering by size, shape, and location
- Seed-fill based region growing for component grouping
- Text/image separation using morphological closing and component analysis
- Foundation for Tesseract's layout analysis pipeline

### Language / Platform

- **Language:** ANSI C (endian-independent)
- **Platform:** Cross-platform (Linux, macOS, Windows via MinGW/Cygwin/MSVC)
- **Dependencies:** Optional: libpng, libjpeg, libtiff, zlib, libwebp, libopenjp2, giflib

### License

BSD 2-Clause License (permissive; requires copyright notice, modified versions must be marked)

### Status

- **Actively maintained.** Current version: 1.87.0
- Regular releases with bug fixes and new features
- Over 140 regression tests provided
- Essential dependency of Tesseract -- maintenance is ongoing

### URLs

- Official site: http://www.leptonica.org
- GitHub: https://github.com/DanBloomberg/leptonica
- Document image analysis docs: https://tpgit.github.io/UnOfficialLeptDocs/leptonica/document-image-analysis.html
- Skew detection paper: http://www.leptonica.org/papers/docskew.pdf
- Library overview: http://www.leptonica.org/library-overview.html
- Selected publications: http://www.leptonica.org/selected-pubs.html

---

## 6. ScanTailor

### Description

ScanTailor is an interactive post-processing tool for scanned pages. It is designed for the book scanning community and provides a streamlined workflow for cleaning up raw scans: splitting dual-page spreads, deskewing, detecting content areas, removing margins, and binarizing output images. While not a layout analysis research tool per se, its content detection and page geometry algorithms are relevant to document image analysis.

### Developer / Institution

- **Joseph Artsimovich** (original developer, 2007-2014)
- **Nate Craun** (maintainer after 2014)
- **4lex4 / ScanTailor Advanced** (community fork with merged features and improvements)

### Key Features

- **Fix orientation:** Automatic and manual page rotation
- **Split pages:** Automatic detection and splitting of dual-page spreads into individual pages. Algorithm detects the fold/gutter between pages using edge detection and projection analysis.
- **Deskew:** Automatic skew detection and correction. Supports both auto and manual modes.
- **Select content:** Automatic detection of the content area within margins. Three detection modes: cautious, normal, and aggressive.
- **Margins:** Configurable margin addition around detected content
- **Output:** Binarization with multiple algorithms:
  - Otsu global thresholding
  - Sauvola local adaptive binarization
  - Wolf binarization
  - Option to normalize illumination before binarization
- **Page detection:** Detects page boundaries in scans with dark/black margins
- **Batch processing:** CLI mode for automated processing of large scan sets

### Layout Analysis Capabilities

- Content area detection (distinguishing text/image content from margins and background)
- Page boundary detection
- Dual-page split detection
- Skew angle estimation
- Not designed for fine-grained layout analysis (no region classification, no text line segmentation)

### Language / Platform

- **Language:** C++ with Qt (GUI framework)
- **Platform:** Cross-platform (Linux, macOS, Windows)
- **Build:** CMake-based

### License

GNU General Public License v3 (GPLv3)

### Status

- **Original ScanTailor:** Effectively unmaintained since ~2014
- **ScanTailor Advanced:** Actively maintained community fork, merging features from ScanTailor Featured and ScanTailor Enhanced. Continues to receive updates.

### URLs

- Official site: https://scantailor.org/
- Original repository: https://github.com/scantailor/scantailor
- ScanTailor Advanced: https://github.com/4lex4/scantailor-advanced
- SourceForge (original): https://sourceforge.net/projects/scantailor/

---

## 7. PRImA Tools

### Description

PRImA (Pattern Recognition and Image Analysis) Research Lab at the University of Salford (UK) develops tools and datasets for document layout analysis research. Their tools have been central to ICDAR competition infrastructure and provide the de facto standard for document layout ground-truthing and evaluation. The **PAGE (Page Analysis and Ground-truth Elements) XML format** they developed is widely used across the document analysis community.

### Developer / Institution

- **PRImA Research Lab**, University of Salford, Greater Manchester, UK
- Key researchers: Apostolos Antonacopoulos, Stefan Pletschacher, Christian Clausner

### Tools

#### 7a. Aletheia

- **Description:** Advanced system for document layout and text ground-truthing. Designed for production environments (libraries, digitization centers). Provides automated and semi-automated annotation tools refined through feedback from major European libraries.
- **Key features:**
  - Region-level layout annotation (text, image, table, separator, etc.)
  - Text line and word level annotation
  - Text content ground-truthing (transcription)
  - Multiple automated assistance tools for faster annotation
  - Export to PAGE XML 2010 format
  - Import/viewing of ALTO XML, FineReader XML, and hOCR formats
- **Status:** Actively maintained. Aletheia 3.0 is the latest major version.
- **Platform:** Windows (primary), Java-based components
- **License:** Free for research use (proprietary; not open source)
- **Web version:** https://github.com/PRImA-Research-Lab/prima-aletheia-web (PAGE XML viewer/editor)

#### 7b. Performance Evaluation Tools

- **Description:** Framework for evaluating layout analysis method performance. Uses an interval-based geometric representation of regions for combined efficiency and accuracy measurement.
- **Key features:**
  - Region-level evaluation (IoU, precision, recall, F1)
  - Text line and word level evaluation
  - Reading order evaluation
  - Sophisticated measures beyond simple benchmarking
  - Used in all ICDAR Page Segmentation competitions (2003-2017+)
- **Status:** Maintained for ongoing ICDAR competitions (RDCL series)
- **Competitions supported:** ICDAR 2003-2017 Page Segmentation, Historical Document Layout Analysis Competition, Historical Newspaper Layout Analysis

#### 7c. PAGE Format and Libraries

- **Description:** XML-based format for representing page image content and structure. Records image characteristics (borders, geometric distortions, binarization info) plus layout structure and text content.
- **Key features:**
  - Hierarchical region representation (page > region > text line > word > glyph)
  - Polygon-based region boundaries (not just bounding boxes)
  - Reading order specification
  - Metadata for image processing steps
  - Platform-independent Java and C++ libraries
- **Libraries:**
  - Java PAGE Libraries: https://www.primaresearch.org/tools/PAGELibraries
  - C++ PAGE Libraries available
  - PAGE Extractor/Exporter: Command-line tool for extracting snippets and serializing text
  - PAGE Viewer: Simple viewer for layout and text content

### URLs

- PRImA tools page: https://www.primaresearch.org/tools
- Aletheia: https://www.primaresearch.org/tools/aletheia
- PAGE format paper: https://www.researchgate.net/publication/220931202
- Aletheia paper (ICDAR 2011): https://www.primaresearch.org/www/assets/papers/ICDAR2011_Clausner_Aletheia.pdf

---

## 8. DIVA Tools (University of Fribourg)

### Description

The DIVA (Document, Image and Video Analysis) group at the University of Fribourg (Switzerland) has been a major contributor to historical document analysis research for over 15 years. Their tools span annotation, evaluation, and web-service infrastructure for document image analysis methods. While some of their more recent tools use deep learning, the earlier tools and the evaluation/annotation infrastructure are classical.

### Developer / Institution

- **DIVA Group**, Department of Informatics, University of Fribourg, Switzerland
- Key researchers: Rolf Ingold, Marcus Liwicki, Andreas Fischer

### Tools

#### 8a. DIVAServices

- **Description:** RESTful web service framework for Document Image Analysis methods. Provides a standardized API for accessing and sharing DIA methods. Methods are packaged as Docker images, solving dependency and reproducibility issues.
- **Key features:**
  - ~20 DIA methods available as web services
  - Docker-based method deployment
  - RESTful API for method invocation
  - Community sharing platform
- **Language:** Node.js (backend), Docker
- **Status:** Available but limited recent activity
- **URL:** https://github.com/lunactic/DIVAServices

#### 8b. DIVA Layout Analysis Evaluator

- **Description:** Evaluation tool for the ICDAR 2017 competition on Layout Analysis for Challenging Medieval Manuscripts.
- **Key features:**
  - Pixel-level evaluation (IoU, precision, recall, F1)
  - Support for overlapping classes (main text, decorations, comments, background)
  - Visualization of evaluation results
- **Language:** Python/Java
- **URL:** https://github.com/DIVA-DIA/DIVA_Layout_Analysis_Evaluator

#### 8c. DIVA Line Segmentation Evaluator

- **Description:** Evaluation tool for text line segmentation, also from the ICDAR 2017 competition.
- **URL:** https://github.com/DIVA-DIA/DIVA_Line_Segmentation_Evaluator

#### 8d. DivAnnotation

- **Description:** Layout annotation and transcription tool for historical document images.
- **URL:** https://github.com/DIVA-DIA/DivAnnotation

#### 8e. DIVA-HisDB

- **Description:** Precisely annotated dataset of 150 pages from three medieval manuscripts. Includes pixel-level annotations for layout analysis, text line segmentation, binarization, and writer identification tasks.
- **URL:** https://www.unifr.ch/inf/diva/en/research/software-data/diva-hisdb.html

#### 8f. DeepDIVA / DIVA-DAF (post-classical, included for completeness)

- **DeepDIVA:** Python/PyTorch framework for reproducible deep learning experiments. Now **deprecated**.
- **DIVA-DAF:** Successor to DeepDIVA. Deep learning framework for historical document image analysis. Active.
- **URLs:** https://github.com/DIVA-DIA/DeepDIVA, https://github.com/DIVA-DIA/DIVA-DAF

### License

Varies by tool; generally open source (check individual repositories).

### URLs

- DIVA Group homepage: https://www.unifr.ch/inf/diva/en/
- DIVA-DIA GitHub organization: https://github.com/DIVA-DIA
- Tools page: https://www.unifr.ch/inf/diva/en/resources/software-tools.html

---

## 9. Matlab Implementations

### Description

Several Matlab implementations for document layout analysis and text line segmentation exist on the MathWorks File Exchange and in academic repositories. These are typically research prototypes implementing specific algorithms from published papers rather than full production systems.

### Notable Implementations

#### 9a. Text Line Extraction using Projection Profiles

- **Description:** Implements horizontal projection profile analysis for text line segmentation. Sums pixel values row-by-row and applies thresholding to identify line boundaries (valleys between text lines).
- **Method:** Classical projection-based approach -- one of the simplest and most widely taught methods for line segmentation
- **URL:** https://www.mathworks.com/matlabcentral/fileexchange/62829-text-line-extraction-using-projection-profiles

#### 9b. Document Image Segmentation (File Exchange)

- **Description:** General document image segmentation code
- **URL:** https://www.mathworks.com/matlabcentral/fileexchange/30664-segmentation

#### 9c. Common Matlab Approaches in Literature

Many published pre-DL papers on document layout analysis provide Matlab reference implementations for:

- **X-Y Cut algorithm:** Recursive top-down page segmentation by alternating horizontal and vertical cuts at whitespace valleys
- **Run-length smearing:** Horizontal/vertical smearing of black pixels followed by connected component analysis
- **Projection profile analysis:** Horizontal and vertical projection profiles for line/column detection
- **Voronoi-based segmentation:** Voronoi diagram construction from connected components for region boundary detection
- **Hough transform:** For skew detection and line detection in document images

### Language / Platform

- **Language:** Matlab / GNU Octave compatible (in some cases)
- **Platform:** Cross-platform (wherever Matlab runs)
- **License:** Varies; File Exchange submissions are typically BSD-licensed

### Status

Most are academic prototypes with no ongoing maintenance. Useful as reference implementations for understanding classical algorithms.

---

## 10. Other Notable Tools

### 10a. LAREX

- **Description:** Semi-automatic open-source tool for Layout Analysis and Region Extraction on early printed books. Uses a rule-based connected components approach that is fast and comprehensible. Based on two key assumptions: (1) related characters/words/lines are spatially closer than unrelated ones, and (2) pages within the same book have similar layouts.
- **Developer:** University of Wurzburg (Christian Reul, Uwe Springmann). Part of the OCR4all ecosystem.
- **Key features:**
  - Rule-based connected component segmentation
  - User-driven with intuitive manual correction
  - Fine-grained region classification (body text, heading, marginalia, image, etc.)
  - Reading order specification
  - PAGE XML output for OCR workflow integration
  - Reduced human annotation effort from ~39 hours to ~8 hours on test collections
- **Language:** Java (backend), JavaScript (web frontend)
- **License:** Open source (GPL v2)
- **Status:** Actively maintained as part of OCR4all
- **URL:** https://github.com/OCR4all/LAREX
- **Paper:** https://arxiv.org/abs/1701.07396

### 10b. Kraken

- **Description:** Turn-key OCR system optimized for historical and non-Latin script material. Forked from OCRopus/ocropy with added support for right-to-left scripts and improved layout analysis.
- **Developer:** Benjamin Kiessling, Ecole Pratique des Hautes Etudes, Universite PSL (Paris). Closely linked to the eScriptorium transcription platform.
- **Key features:**
  - Full pipeline: binarization, layout analysis (region + baseline segmentation), text recognition
  - Baseline-based text line detection (not bounding-box-only)
  - Support for right-to-left and bidirectional scripts
  - hOCR and ALTO XML output
  - Trainable segmentation and recognition models
- **Language:** Python
- **License:** Apache License 2.0
- **Status:** Actively maintained and developed
- **URL:** https://github.com/mittagessen/kraken
- **Documentation:** https://kraken.re/

### 10c. OCR4all

- **Description:** Web-based open-source tool providing a (semi-)automatic OCR workflow for historical printings. Integrates multiple tools: OCRopus (preprocessing, line segmentation), LAREX (region segmentation), and Calamari (text recognition).
- **Developer:** University of Wurzburg (Christian Reul et al.)
- **Key features:**
  - Web-based GUI accessible to non-technical users
  - Complete pipeline: preprocessing, layout segmentation (LAREX), line segmentation, OCR (Calamari), ground truth production
  - PAGE XML throughout the workflow
  - Docker-based deployment
- **Language:** Java, Python, JavaScript
- **License:** Open source (MIT)
- **Status:** Actively maintained
- **URL:** https://github.com/OCR4all/OCR4all
- **Website:** https://www.ocr4all.org/

### 10d. OCR-D

- **Description:** Coordinated project for advancing OCR on Germany's printed cultural heritage (16th-19th century). Provides a modular, open-source framework and ecosystem where individual tools (including many listed in this document) can be composed into full OCR pipelines via standardized interfaces.
- **Developer:** Coordinated by Herzog August Library (Wolfenbuttel), funded by DFG (German Research Foundation). Multiple contributing institutions.
- **Key features:**
  - Standardized specifications for tool interoperability
  - Python reference implementation (`ocrd` CLI)
  - Wrappers for many tools: Tesseract, Kraken, Calamari, Olena, etc.
  - Ground truth and training data management
  - Focus on Optical Layout Recognition (OLR) as a key processing step
- **Language:** Python (framework), various (individual tools)
- **License:** Open source (Apache 2.0 for core)
- **Status:** Actively developed and funded
- **URL:** https://ocr-d.de/en/about
- **GitHub:** https://github.com/OCR-D

### 10e. Calamari

- **Description:** High-performance OCR line recognition engine using deep neural networks (TensorFlow-based). Not a full OCR pipeline -- focuses solely on the recognition step (line image to text). Designed to be integrated into larger pipelines (e.g., OCR4all, OCR-D).
- **Developer:** University of Wurzburg (Christoph Wick, Christian Reul)
- **Key features:**
  - Deep neural network-based line recognition
  - Native support for pretraining and voting (ensemble methods)
  - Easy integration as a Python package
  - Designed for historical documents
- **Language:** Python (TensorFlow)
- **License:** Apache License 2.0
- **Status:** Actively maintained
- **Note:** Included here because it is commonly paired with classical layout analysis tools (LAREX, OCRopus segmentation) in historical document workflows.

---

## Summary Comparison Table

| Tool | Developer | Language | Layout Analysis Method | License | Status | Primary Use Case |
|------|-----------|----------|----------------------|---------|--------|-----------------|
| **OCRopus/OCRopy** | T. Breuel (DFKI/Google) | Python 2 | Whitespace rectangles, morphological smearing, CC analysis | Apache 2.0 | Archived | General OCR pipeline |
| **Tesseract v3** | R. Smith (HP/Google) | C++ | Tab-stop detection, CC analysis, hybrid bottom-up/top-down | Apache 2.0 | Legacy (available in v4/5) | General OCR |
| **GAMERA** | JHU / HS Niederrhein | Python + C++ | CC analysis, kNN classification, plugin-based | GPL v2+ | Low activity (Gamera 4) | Structured docs, music |
| **Olena/SCRIBO** | LRDE, EPITA (Paris) | C++ | Morphological, generic programming-based segmentation | GPL | Unmaintained (forks active) | DIA research, binarization |
| **Leptonica** | D. Bloomberg | C | Morphological operations, CC analysis, skew detection | BSD 2-Clause | Actively maintained | Image processing library |
| **ScanTailor** | J. Artsimovich | C++ (Qt) | Content detection, page splitting, deskewing | GPL v3 | Community fork active | Scan post-processing |
| **PRImA Aletheia** | U. Salford | Java/Windows | Ground-truthing, evaluation (not segmentation) | Free for research | Active | Ground truth, evaluation |
| **PRImA PAGE Tools** | U. Salford | Java, C++ | Format libraries, evaluation framework | Free for research | Active | Interoperability standard |
| **DIVA Evaluators** | U. Fribourg | Python/Java | Evaluation tools (IoU, pixel-level) | Open source | Available | Competition evaluation |
| **DIVAServices** | U. Fribourg | Node.js/Docker | Web service framework for DIA methods | Open source | Low activity | Method sharing platform |
| **LAREX** | U. Wurzburg | Java/JS | Rule-based CC segmentation | GPL v2 | Actively maintained | Historical book segmentation |
| **Kraken** | EPHE/PSL (Paris) | Python | Baseline segmentation, trainable models | Apache 2.0 | Actively maintained | Historical/non-Latin OCR |
| **OCR4all** | U. Wurzburg | Java/Python/JS | Integrates LAREX + OCRopus | MIT | Actively maintained | End-to-end historical OCR |
| **OCR-D** | HAB Wolfenbuttel + consortium | Python | Framework composing multiple tools | Apache 2.0 | Actively developed | German cultural heritage |
| **Matlab (various)** | Various academics | Matlab | Projection profiles, X-Y cut, smearing | Varies (BSD) | Unmaintained prototypes | Algorithm prototyping |

---

## Key Observations

1. **Modular ecosystem:** Most tools focus on specific pipeline stages (binarization, segmentation, recognition) rather than providing monolithic solutions. The trend toward standardized interfaces (PAGE XML, OCR-D specifications) enables mixing and matching.

2. **Classical methods still in use:** Even in modern (2020s) OCR workflows, classical layout analysis components from OCRopus, Tesseract, and Leptonica remain in active use, often as preprocessing steps before deep learning-based recognition.

3. **Ground truth infrastructure matters:** PRImA's tools and the PAGE XML format have become infrastructure standards. Any new layout analysis method is likely to be evaluated using PRImA's evaluation tools and datasets.

4. **Historical document focus:** A disproportionate number of tools specifically target historical documents (LAREX, Kraken, OCR4all, OCR-D, DIVA tools), reflecting the difficulty of applying standard OCR to degraded, complex-layout historical materials.

5. **Maintenance patterns:** Tools developed by individual researchers (OCRopus, ScanTailor) tend to become unmaintained, while institutionally backed projects (Tesseract/Google, OCR-D/DFG, PRImA/Salford) or community forks (ScanTailor Advanced, Kraken) show better longevity.
