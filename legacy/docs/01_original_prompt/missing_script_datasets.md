# Under-Represented Script Datasets & Reading Order Resources

> **⚠️ Historical reference.** Content migrated to `library/topics/` per the
> research-resource-collection design (`docs/superpowers/specs/2026-05-11-research-resource-collection-design.md`).
> This file is preserved for provenance and may be out of date. For current
> entries, see the relevant topic folder under `library/`. Banner added M1, 2026-05-12.

Datasets for scripts/tasks with very limited coverage.

---

## Ottoman Turkish

| Dataset | Year | Size | Annotations | Access |
|---------|:----:|------|-------------|--------|
| **DOCORPORA HTR GT** | 2023 | 386 pages | Line-level transcriptions (PAGE XML) | Free (Transkribus) |
| **Ottoman Population Registers** | 2020 | 173 pages | 4-class pixel segmentation (dhSegment) | Contact authors (Koc Univ.) |

**Gap:** No layout analysis dataset with region polygons exists for Ottoman manuscripts.

## Persian/Farsi

| Dataset | Year | Size | Annotations | Access |
|---------|:----:|------|-------------|--------|
| **BADAM** (includes Persian) | 2019 | ~400 pages | Baselines only (PAGE XML) | Zenodo |
| **PHTD** | 2011 | 140 docs, 1,787 lines | Line/word segmentation | Contact authors |
| **OIN dataset** (Fateh et al.) | 2024 | TBD | DLA + TLD for Persian | Via paper |

**Gap:** Major gap — no historical Persian manuscript layout dataset with region annotations exists.

## Ethiopian (Ge'ez)

| Dataset | Year | Size | Annotations | Access |
|---------|:----:|------|-------------|--------|
| **HHD-Ethiopic** | 2024 | ~80K line images, 1,700 pages | Line-level transcriptions | Free (HuggingFace) |
| **Beta masaheft** | 2022 | ~50K words, ~12 manuscripts | Line transcriptions (Transkribus) | Free (Transkribus model) |

**Gap:** No Ge'ez layout segmentation dataset exists.

## Syriac

| Dataset | Year | Size | Annotations | Access |
|---------|:----:|------|-------------|--------|
| **KHAMIS** | 2024 | 624 sentences, 32 writers | Sentence images + transcriptions | Free (Kaggle) |
| **DASH** | 2021 | 1,432 pages, 67K letter images | Character-level bounding boxes | Free (dash.stanford.edu) |
| **Qoruyo** | 2019 | 3 script variants | HTR models (Transkribus) | Being restored |
| **U-DIADS-Bib** (1 Syriac MS) | 2023 | ~50 pages | 6-class pixel layout | Free |

**Gap:** No dedicated Syriac layout segmentation dataset.

---

## Reading Order Datasets

| Dataset | Year | Size | Historical? | Reading Order Type | Access | URL |
|---------|:----:|------|:-----------:|-------------------|--------|-----|
| **CHURRO-DS** | 2025 | 99,491 pages, 46 langs | **Yes** | Page-level transcriptions in reading order | Free (HF) | `github.com/stanford-oval/Churro` |
| **TextBite** | 2025 | 8,449 pages (Czech) | **Yes** | Segment relationships with directed order | Free (Zenodo) | `zenodo.org/records/15113923` |
| **MTHv2** | 2020 | 3,199 images (Chinese) | **Yes** | Line annotations saved in reading order | Free (GitHub) | `github.com/HCIILAB/MTHv2_Datasets_Release` |
| **OmniDocBench** | 2025 | 1,355 pages | No | Block + span level reading order | Free (HF) | `huggingface.co/datasets/opendatalab/OmniDocBench` |
| **ROOR** | 2024 | Multiple datasets reannotated | No | Pairwise ordering relations | Free (GitHub) | `github.com/chongzhangFDU/ROOR-Datasets` |
| **ReadingBank** | 2021 | 500K pages | No | Word-level reading order | Free (GitHub) | `github.com/doc-analysis/ReadingBank` |

**Key finding:** CHURRO-DS (Stanford, 2025) is a breakthrough — 99K historical pages across 46 languages with reading-order transcriptions. This is the largest historical reading order resource.
