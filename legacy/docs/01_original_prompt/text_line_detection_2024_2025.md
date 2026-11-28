# Text Line Detection & Segmentation: 2024-2025 Update

> **⚠️ Historical reference.** Content migrated to `library/topics/` per the
> research-resource-collection design (`docs/superpowers/specs/2026-05-11-research-resource-collection-design.md`).
> This file is preserved for provenance and may be out of date. For current
> entries, see the relevant topic folder under `library/`. Banner added M1, 2026-05-12.

Latest methods and findings since HI-SAM (Jan 2024).

---

## Key New Papers

### Few-Shot & Competition Results

| Paper | Year | Venue | Key Finding |
|-------|:----:|-------|-------------|
| **Sterzinger et al.** — Few-Shot Connectivity-Aware TLS | 2025 | arXiv | UNet++ with EfficientNet-B4 + connectivity-aware loss; 200% improvement on U-DIADS-TL with only 3 training images | `arxiv.org/abs/2508.19162` |
| **ICDAR 2025 FEST Competition** | 2025 | ICDAR | 11 teams; **1st: HookFormer** (multiscale Transformer, cross-attention Swin blocks); 4th place used traditional CV only | `arxiv.org/abs/2509.12965` |

### SAM-Based

| Paper | Year | Venue | Key Finding |
|-------|:----:|-------|-------------|
| **Hi-SAM** (Ye et al.) | 2024 | **TPAMI** (accepted Nov 2024) | +4.73% PQ, +5.39% F1 at text-line level; 20x fewer training epochs than specialists | `arxiv.org/abs/2401.17904` |
| **CHSAM** | 2025 | ICDAR | Conv2d-Adapters for SAM; outperforms baseline SAM on deformed text | ICDAR 2025 proceedings |

### Instance Segmentation vs U-Net

| Paper | Year | Venue | Key Finding |
|-------|:----:|-------|-------------|
| **Mask-RCNN vs U-Net** | 2024 | J. Imaging | **Mask-RCNN outperforms ARU-Net, dhSegment, Doc-UFCN** on historical docs; native instance seg, no post-processing | `mdpi.com/2313-433X/10/3/65` |
| **Islam et al.** — Instance Seg for Lines | 2023 | IJDAR | End-to-end instance seg across 9 datasets, 0.858 pixel IoU | `github.com/AdeelaIslam/HLExt-via-IS` |

### Arabic / RTL Specific

| Paper | Year | Venue | Key Finding |
|-------|:----:|-------|-------------|
| **GAN-based TLS** (Ozseker et al.) | 2024 | IJDAR | Image-to-image GAN; best on VML-MOC (Arabic with touching chars, diacritics) | `doi.org/10.1007/s10032-024-00488-5` |
| **HATFormer** | 2024 | arXiv | Transformer for Arabic HTR; 8.6% CER, 51% improvement over baselines | `arxiv.org/abs/2410.02179` |
| **Fateh et al.** — Persian/Arabic | 2024 | Engineering Reports | DLA + TLD for Persian; introduces OIN dataset | `doi.org/10.1002/eng2.12832` |

### Chinese / Other Scripts

| Paper | Year | Venue | Key Finding |
|-------|:----:|-------|-------------|
| **SegHist** | 2024 | ICDAR | Text Kernel Stretching for high-aspect-ratio Chinese text lines; SOTA on CHDAC | `arxiv.org/abs/2406.15485` |
| **Egyptian Papyri TLS** (Unter) | 2024 | ICDAR | Mask R-CNN works well on fragmentary hieratic texts | ICDAR 2024 proceedings |

### Curved Baselines

| Paper | Year | Venue | Key Finding |
|-------|:----:|-------|-------------|
| **DocMatcher** (Hertlein et al.) | 2025 | WACV | Structural + textual line matching for dewarping; +32.6% on Local Distortion | `github.com/FelixHertlein/doc-matcher` |
| **GAM-based rectification** | 2024 | MDPI Forecasting | Generalized additive models for curved text rectification | `mdpi.com/2624-6120/5/4/39` |

### DETR for Documents (Layout, not lines yet)

| Paper | Year | Venue | Key Finding |
|-------|:----:|-------|-------------|
| **PP-DocLayoutV2** (Baidu) | 2025 | arXiv | RT-DETR for 23 layout types; 90.4% mAP; includes reading order prediction | `arxiv.org/abs/2503.17213` |

---

## New Surveys

| Survey | Year | Venue | Scope |
|--------|:----:|-------|-------|
| **Systematic Review of TLS/Baseline Detection** | 2025 | IJDAR | 49 studies from 2019-2024; first systematic review for historical docs | `doi.org/10.1007/s10032-025-00526-w` |
| **Arabic HTR SLR** | 2025 | ETASR | DL for Arabic HTR 2020-2025, including segmentation | `etasr.com` |
| **HTR Survey** | 2025 | arXiv | Broad HTR survey covering line detection | `arxiv.org/abs/2502.08417` |

---

## Tool Updates

### kraken 7.0.0 (Feb-Mar 2025)
- **Hybrid neural reading order** prediction
- Plugin system + persistent YAML config
- Region-only segmentation models
- WandB logging
- Cosine LR scheduling fix
- Python 3.10-3.13 support

### Laypa (KNAW-HuC)
- Modern alternative: ResNet + Feature Pyramid + Detectron2
- Docker available: `loghi/docker.laypa`
- URL: `github.com/knaw-huc/laypa`

---

## Confirmed Research Gaps (2025)

1. **GNN for text lines** — no follow-up to Mechi et al. 2023; wide open
2. **DETR/RT-DETR for text LINE detection** — used for layout regions only, not fine-grained lines
3. **Mask2Former for text lines** — zero published work despite being SOTA for general instance seg
4. **SAM2/SAM3 for document text lines** — not yet applied beyond Hi-SAM/CHSAM
5. **Domain adaptation** — under-published; mostly framed as few-shot
6. **SOLOv2 for text lines** — only preliminary Tibetan work

---

## Key Takeaway for LTU Project

**Mask-RCNN has been shown to outperform U-Net variants (including ARU-Net) for text line instance segmentation** (2024 comparison). This challenges the assumption that semantic segmentation + clustering is the best paradigm. Combined with FEST results (HookFormer winning with multiscale Transformers), the field is moving toward:

1. Instance/panoptic segmentation (skip the clustering step)
2. Few-shot adaptation (3 images per manuscript)
3. Transformer-based architectures (HookFormer, SegHist)

**HI-SAM accepted at TPAMI** — this elevates it from arXiv preprint to top venue, making it a stronger baseline to build on.
