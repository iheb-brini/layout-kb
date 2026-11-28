# Complex Historical Layout Analysis Datasets

Region-level annotations (polygons, masks, bounding boxes) for layout categories.

---

## Highly Complex / Multi-Category

| Dataset | Year | Size | Region Types | Format | Script | Access | URL |
|---------|:----:|------|:---:|--------|--------|--------|-----|
| **SCUT-CAB** | 2022 | 4,000 pg | 27 logical categories + reading order | COCO bbox | Chinese | Free | `github.com/HCIILAB/SCUT-CAB_Dataset_Release` |
| **M6Doc** | 2023 | 9,080 pg | 74 categories | bbox | CN/EN | Free | `github.com/HCIILAB/M6Doc` |
| **Comp-HRDoc** | 2024 | 1,500 docs | Hierarchical + reading order + TOC | custom | EN | Free | `github.com/microsoft/CompHRDoc` |
| **DocHieNet** | 2024 | 1,673 docs | Multi-level hierarchical, 50 doc types | custom | EN/CN | ACL | `aclanthology.org/2024.emnlp-main.65` |
| **Indiscapes2** | 2021 | ~600+ pg | 9 instance types (lines, holes, decorators) | polygon masks | Indic | IHDIA portal | `ihdia.iiit.ac.in` |

## Arabic / Islamic Manuscripts

| Dataset | Year | Size | Region Types | Format | Access | URL |
|---------|:----:|------|:---:|--------|--------|-----|
| **Muharaf** | 2024 | 1,644 pg | Polygonal lines + page elements (graphics, signatures, crossed-out) | PAGE-XML/JSON | Zenodo (CC BY-NC-SA) | `github.com/mehreenmehreen/muharaf` |
| **BE-Arabic-9K** | 2021 | 9,000 pg (1,500 annotated) | Region segmentation by function | bbox | Free | `github.com/wdqin/BE-Arabic-9K` |
| **RASM2018** | 2018 | 120 pg | Margins, tables, diagrams, figures | PAGE XML | Free (PRImA) | `primaresearch.org/datasets/RASM2018` |
| **RASAM** | 2021 | 450 pg | Text-regions, baselines | PAGE XML | Free | `github.com/calfa-co/rasam-dataset` |

## Medieval European Manuscripts

| Dataset | Year | Size | Region Types | Format | Access | URL |
|---------|:----:|------|:---:|--------|--------|-----|
| **CATMuS Medieval Seg.** | 2024 | 200+ MSS, 10 langs | SegmOnto zones (Main, Margin, Numbering, DropCapital) | PAGE/ALTO | Free (HF) | `huggingface.co/datasets/CATMuS/medieval-segmentation` |
| **CoMMA** | 2025 | 32,700 MSS, 3.3B tokens | Main text/margin/interlinear | multiple | Research | `huggingface.co/comma-project` |
| **HORAE-LSv2** | 2025 | 555 pg, 334 MSS | 7 element types (text, decorations, structural) | CSV/YOLO | Free (Zenodo) | `zenodo.org/records/16919911` |
| **CREMMA Medieval** | 2022 | 15 MSS | SegmOnto zones | ALTO | Free (CC-BY) | `github.com/HTR-United/cremma-medieval` |
| **HTRomance** | 2024 | Multiple corpora | SegmOnto zones | ALTO/PAGE | Free (Zenodo) | `github.com/HTRomance-Project` |
| **Diachronic Doc.** | 2024 | 7,254 pg (1600-2024) | Semantic layout (TEI-mapped, SegmOnto) | bbox | HAL | `arxiv.org/abs/2411.10068` |
| **TranscriboQuest** | 2024 | 808 lines | Layout zones, multi-column | ALTO | Free (Zenodo) | `zenodo.org/records/13757440` |

## Historical Newspapers

| Dataset | Year | Size | Region Types | Format | Access | URL |
|---------|:----:|------|:---:|--------|--------|-----|
| **American Stories** | 2023 | 20M scans (2,202 labeled) | 8+ classes (articles, headlines, ads, illustrations) | COCO bbox | Free (HF) | `huggingface.co/datasets/dell-research-harvard/AmericanStories` |
| **Newspaper Navigator** | 2020 | 16M pages | 7 visual content classes | bbox | Public domain | `github.com/LibraryOfCongress/newspaper-navigator` |
| **BnL Luxembourg** | ongoing | 800K+ pg | Article-level METS/ALTO | METS/ALTO | Free | `data.bnl.lu/data/historical-newspapers` |
| **Reichsanzeiger-GT** | 2024 | 101 pg | Text/table regions, 65K text regions | PAGE XML | Free | `github.com/UB-Mannheim/reichsanzeiger-gt` |
| **AustrianNewspapers** | 2023 | 161 pg | Text regions + baselines | PAGE XML | Free (Zenodo) | `github.com/UB-Mannheim/AustrianNewspapers` |
| **GBN** | 2020 | 152 pg | Layout GT | PAGE XML | Free | `web.inf.ufpr.br/vri/databases/gbn` |

## East/South Asian

| Dataset | Year | Size | Region Types | Format | Access | URL |
|---------|:----:|------|:---:|--------|--------|-----|
| **M5HisDoc** | 2023 | 8,000 pg | Text lines + reading order, 5 styles | bbox | Free | `github.com/HCIILAB/M5HisDoc` |
| **HisDoc1B** | 2025 | 3M+ images | Text blocks + char bbox + reading order | JSON | Application | `github.com/SCUT-DLVCLab/HisDoc1B` |
| **PALM-LAY** | 2025 | 566 pg, 6 scripts | 7 region categories | bbox | GitHub | `github.com/back-kh/PALM-LAY` |
| **SleukRith** | 2017 | 657 pg | Polygon chars/words/lines | XML | Free | `github.com/donavaly/SleukRith-Set` |
| **PKLAD** (Tibetan) | 2021 | 178 pg | Sub-line level instance masks | masks | Paper | IEEE Access |

## Reading Order + Hierarchical

| Dataset | Year | Size | Reading Order Type | Access | URL |
|---------|:----:|------|-------------------|--------|-----|
| **CHURRO-DS** | 2025 | 99,491 pg, 46 langs | Page-level with MarginalNote/Figure/List tags | Free | `github.com/stanford-oval/Churro` |
| **OmniDocBench** | 2025 | 1,355 pg | 15 block + 4 span types with reading order | Free | `github.com/opendatalab/OmniDocBench` |
| **Comp-HRDoc** | 2024 | 1,500 docs | Hierarchical nesting + reading order | Free | `github.com/microsoft/CompHRDoc` |
| **SCUT-CAB** | 2022 | 4,000 pg | 27 categories + reading order | Free | `github.com/HCIILAB/SCUT-CAB_Dataset_Release` |

## Tools & Standards

| Resource | Description | URL |
|----------|-------------|-----|
| **SegmOnto** | Standardized vocabulary for layout zones (MainZone, MarginZone, etc.) | `segmonto.github.io` |
| **Eynollah (SBB)** | 13 pixel-segmentation models for historical doc layout | `huggingface.co/SBB` |
| **OCR-D GT** | German historical prints 1500-1900, PAGE XML | `ocr-d.de/en/data` |
| **HTR-United** | 50+ GT datasets with layout annotations | `htr-united.github.io` |

---

## Key Findings

- **Largest historical layout dataset:** HisDoc1B (3M+ images, Chinese) and CHURRO-DS (99K pages, multilingual)
- **Most categories:** M6Doc (74 labels), SCUT-CAB (27 logical categories)
- **Arabic layout gap partially closed:** Muharaf (1,644 pg) and BE-Arabic-9K (9,000 pg) are new substantial resources
- **SegmOnto ecosystem growing:** CATMuS, CREMMA, HTRomance, Gallic(orpor)a, Diachronic all use standardized vocabulary
- **Reading order datasets emerging:** Comp-HRDoc, SCUT-CAB, CHURRO-DS, OmniDocBench all include reading order
- **Still missing:** Arabic manuscripts with interline marginalia annotations, Persian layout datasets, Ge'ez layout datasets
