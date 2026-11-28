# Complex & Challenging Historical Document Datasets

> **⚠️ Historical reference.** Content migrated to `library/topics/` per the
> research-resource-collection design (`docs/superpowers/specs/2026-05-11-research-resource-collection-design.md`).
> This file is preserved for provenance and may be out of date. For current
> entries, see the relevant topic folder under `library/`. Banner added M1, 2026-05-12.

Extended catalog beyond the standard datasets (cBAD, DIVA-HisDB, PubLayNet, etc.).

---

## Arabic / Islamic Manuscripts

| Dataset | Year | Size | Annotations | Access | URL |
|---------|:----:|------|-------------|--------|-----|
| **Muharaf** | 2024 | 1,600+ pages, 36K lines | Polygons, layout labels, transcriptions | Zenodo (CC BY-NC-SA) | `github.com/mehreenmehreen/muharaf` |
| **RASM2018** | 2018 | 120 pages | Regions, lines, transcriptions (PAGE XML) | Free (PRImA) | `primaresearch.org/datasets/RASM2018` |
| **RASAM** | 2021 | 450 images, 11K lines | Line segmentation, transcription (ALTO XML) | Free (GitHub) | `github.com/calfa-co/rasam-dataset` |
| **KERTAS** | 2018 | 2,000+ images | Dating metadata, century labels | Contact authors | Qatar National Library |
| **VML-HD** | 2017 | 680 pages, 121K sub-words | Sub-word bounding boxes | TC11 | `tc11.cvc.uab.es/datasets/VML-HD_1` |
| **HADARA80P/250P** | 2014 | 80-250 pages | Word-level GT, keyword labels | Free (PRImA/TC11) | Via PRImA |
| **SDADDS-Guelma** | 2025 | 9.6M synthetic images | Line/word/CC level XML | Sample on Zenodo | `zenodo.org/records/10896124` |
| **Ajami (Fulfulde/Hausa)** | 2025 | TBD | Regions, lines, transcriptions (ALTO) | Open-source | ICDAR 2025 |

## Hebrew / Genizah Manuscripts

| Dataset | Year | Size | Annotations | Access | URL |
|---------|:----:|------|-------------|--------|-----|
| **Qumran QSD** | 2025 | 20 fragments (multispectral) | Pixel-level ink/parchment segmentation | Free (GitHub) | `github.com/TAU-CH/qumran_segmentation...` |
| **Tikkoun Sofrim** | 2021 | Multiple manuscripts | Layout, HTR, crowdsourced corrections | Via KTIV | `tikkunsofrim.hypotheses.org` |
| **MiDRASH / Cairo Genizah** | 2024 | 400K fragments, 160M words | Auto transcriptions | Via KTIV | ERC Synergy Grant |

## Medieval European Manuscripts

| Dataset | Year | Size | Annotations | Access | URL |
|---------|:----:|------|-------------|--------|-----|
| **CREMMA Medieval** | 2022 | 693K chars, 15 manuscripts | Lines, transcriptions (ALTO, SegmOnto) | Free (GitHub, CC-BY) | `github.com/HTR-United/cremma-medieval` |
| **CREMMA Medii Aevi** | 2023 | 300K chars, Latin 8th-15th c. | Lines, transcriptions (ALTO, SegmOnto) | Free (GitHub) | `github.com/HTR-United/CREMMA-Medieval-LAT` |
| **CATMuS Medieval** | 2024 | 160K+ lines, 5M+ chars, 10 langs | Transcription GT (PAGE/ALTO) | Free (HuggingFace) | `huggingface.co/datasets/CATMuS/medieval` |
| **CoMMA** | 2025 | 32K manuscripts, 3.3B tokens | Auto transcriptions, layout | Research (Inria) | `inria.hal.science/hal-05299220` |
| **HORAE-LSv2** | 2024 | 555 images, 334 manuscripts | Layout segmentation, decorations | Free (Zenodo) | `zenodo.org/records/16919911` |
| **U-DIADS-Bib** | 2023 | 200 images, Latin+Syriac Bibles | Pixel-precise 6-class layout | Free | `sites.google.com/view/avml-lab-udiadsbib` |
| **HBA 1.0** | 2019 | 4,436 pages, 11 books | Pixel-level text vs graphics, font | ICDAR competition | `hba.litislab.eu` |

## Multi-Script / Multilingual

| Dataset | Year | Size | Scripts | Annotations | Access | URL |
|---------|:----:|------|---------|-------------|--------|-----|
| **PALM-LAY** | 2025 | 566+ pages, 6K+ regions | Tamil, Khmer, Sundanese, Balinese + 2 | 7-class layout regions | GitHub (pending) | `github.com/back-kh/PALM-LAY` |
| **Indiscapes / BHOOMI** | 2019 | 508 images | Multiple Indic scripts | Instance-level layout | IHDIA portal | `ihdia.iiit.ac.in/indiscapes` |
| **SleukRith** | 2017 | 657 pages | Khmer (palm leaf) | Chars, words, lines + polygons | Free (GitHub + HF) | `github.com/donavaly/SleukRith-Set` |
| **HisDoc1B** | 2025 | 3M+ images, 1B+ chars | Chinese historical | Book-level, punctuation, chars | CC BY-NC-ND | `github.com/SCUT-DLVCLab/HisDoc1B` |
| **DeepJiandu** | 2025 | 7,416 images, 99K chars | Chinese (bamboo/wooden slips) | Detection bounding boxes | Research | `scidb.cn` |
| **Digital Peter** | 2021 | 9,694 line images | Russian (Peter the Great) | Line transcriptions | Free (GitHub) | HIP 2021 |

## Historical Tables

| Dataset | Year | Size | Content | Annotations | Access | URL |
|---------|:----:|------|---------|-------------|--------|-----|
| **GloSAT** | 2021 | 500 pages | Meteorological logbooks | Table/cell/heading regions | Free (Zenodo) | `zenodo.org/records/5363457` |
| **UoS Data Rescue** | 2025 | 1,113 logbooks, 594K cells | Historical logbooks | Cell-level annotations | Free (Zenodo) | `zenodo.org/records/15730546` |
| **Finnish Church Records** | 2025 | 200K images, 6M entries | Church migration records | Table detection, cell classification | Free (GitHub) | `github.com/TurkuNLP/finnish-migration-data` |
| **YALTAi/LECTAUREP** | 2022 | 1,110 samples | French notary records | Table zones, text regions (ALTO) | Free (Zenodo) | `zenodo.org/records/6827706` |
| **ICDAR 2019 HDRC** | 2019 | 1,172 images | Chinese family records | Tabular layout, char recognition | TC11 | `tc11.cvc.uab.es` |

## National Archive Datasets

| Dataset | Year | Size | Language | Annotations | Access | URL |
|---------|:----:|------|----------|-------------|--------|-----|
| **Riksarkivet (Swedish)** | 2024 | 565K text lines | Swedish 1600s-1900s | Region/line seg, transcriptions | Free (HuggingFace) | `huggingface.co/Riksarkivet` |
| **Kansallisarkisto (Finnish)** | 2024 | 913K samples | Finnish, Swedish | Line transcriptions | Free (HuggingFace) | `huggingface.co/Kansallisarkisto` |
| **Aarhus (Danish)** | 2024 | 11K+ pages | Danish 1841-1939 | Layout + transcription (ALTO/PAGE) | Free (HF, CC-BY) | `huggingface.co/datasets/aarhus-city-archives/...` |
| **NorHand (Norwegian)** | 2023 | 4,144 pages, 91K lines | Norwegian 19th c. | Line seg, transcriptions (PAGE) | Free | `hugin-munin-project.github.io/data` |
| **READ Bozen** | 2016 | 400 pages | Early Modern German | Line-level (PAGE XML) | Free (Zenodo) | `zenodo.org/records/218236` |

## Historical Newspapers

| Dataset | Year | Size | Language | Annotations | Access | URL |
|---------|:----:|------|----------|-------------|--------|-----|
| **Chronicling Germany** | 2024 | 693 pages, 30K regions | German 1852-1924 | Layout polygons, lines, words | Free (GitHub) | `github.com/Digital-History-Bonn/...` |
| **NewsEye** | 2020 | Historical newspaper pages | German | Baselines, text blocks (PAGE) | Free (Zenodo) | `zenodo.org/records/4943582` |
| **EPFL/Impresso** | 2020 | 4 newspapers | French, German, Lux. | Semantic segmentation | Free (Zenodo) | `zenodo.org/records/3706863` |
| **TextBite** | 2025 | 8,449 pages | Czech 18th-20th c. | Reading-order bounding boxes | Free (Zenodo) | `zenodo.org/records/15113923` |

## Other Notable Datasets

| Dataset | Year | Size | Content | Access | URL |
|---------|:----:|------|---------|--------|-----|
| **LADaS** | 2024 | French 17th c.–present | SegmOnto layout labels (YOLO) | Free (GitHub + HF) | `huggingface.co/datasets/almanach/LADaS` |
| **TexBiG** | 2022 | 52K instances, 19 classes | German historical books (COCO) | Free (Zenodo) | `zenodo.org/records/8347059` |
| **AnnoPage** | 2025 | 7,550 pages, 25 categories | Czech/German non-textual elements | Free (Zenodo) | `zenodo.org/records/12788420` |
| **Gallic(orpor)a** | 2022 | 3.4M layout zones | French 15th-18th c. (SegmOnto) | Project website | `gallicorpora.github.io` |

## Aggregation Resources

| Resource | URL | Coverage |
|----------|-----|----------|
| **HTR-United** | `htr-united.github.io` | 50+ GT datasets in ALTO/PAGE XML |
| **TC11 Repository** | `tc11.cvc.uab.es/datasets` | Dozens of ICDAR competition datasets |
| **PRImA Datasets** | `primaresearch.org/datasets` | HNLA, RDCL, ENP, RASM |
| **Papers With Code** | `paperswithcode.com/task/document-layout-analysis` | Leaderboards and datasets |
| **Nikolaidou et al. survey** | IJDAR 2022 | Systematic catalog of 56+ datasets |
