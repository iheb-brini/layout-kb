# Figure manifest: group `lines` (printed ↔ handwritten, text lines and baselines)

> **Kept files.** After the slides were built, images that no slide uses were removed from this folder to keep the repository small. A row below whose file is absent was gathered and checked but not kept; it can be fetched again from the source in its row. The files in use are listed in `../README.md`.

Gathered 2026-11-29 under `FIGURE_RULES.md`. All licences below were read on that day at the URL given.
15 images saved, 4 fact sheets. ⚑ marks a point the deck owner should know before using the image.

## Images saved

| File | Size (px) | What it shows | Source: paper or dataset, figure number, URL | Licence, and the URL where it was read | Credit line for the slide | Changes made |
| --- | --- | --- | --- | --- | --- | --- |
| `cbad2017-bentham-simple-gt.jpg` | 920 × 1400 | cBAD 2017 **Track A (simple)** training page `UCL_Bentham_SetP/088_112_002`: one text column, 32 baselines (red) and 3 text regions (blue) from its PAGE XML | cBAD 2017 dataset v4, Zenodo 10.5281/zenodo.1491441, member `Train-Baseline Competition - Simple Documents/UCL_Bentham_SetP/088_112_002.jpg` and `page/088_112_002.xml`, pulled from the 4.19 GB zip by HTTP range request (2.2 MB fetched) | CC BY-SA 4.0 · https://zenodo.org/api/records/1491441 (`metadata.license.id = cc-by-sa-4.0`) | cBAD 2017 dataset (Diem, Kleber, Fiel, Grüning, Gatos), Zenodo 10.5281/zenodo.1491441, CC BY-SA 4.0; overlay drawn | Resized from 2691 × 4096 with Pillow; overlay drawn; JPEG q88 |
| `cbad2017-bentham-complex-gt.jpg` | 933 × 1400 | cBAD 2017 **Track B (complex)** training page `UCL_Bentham_SetP/008_029_001`: three columns, deletions, stamp; 173 baselines and the region from its PAGE XML. Pair with the file above (same collection, other track) | Copy of `presentations/dla-historical/figures/cbad2017-bentham-gt.jpg`; track and page id from that deck's `sources.md` line 89; Zenodo 10.5281/zenodo.1491441 | CC BY-SA 4.0 · credit checked in `presentations/dla-historical/README.md`; licence re-read at https://zenodo.org/api/records/1491441 | cBAD 2017 (Diem et al.), Zenodo 10.5281/zenodo.1491441, CC BY-SA 4.0; overlay drawn | None (file copied, renamed to say the track) |
| `cbad2017-abp-printed-form-gt.jpg` | 2000 × 1617 | **Print and handwriting on one page**: a parish register with a pre-printed Fraktur table header and handwritten entries (cBAD 2017 Track B test page `ABP_FirstTestCollection/M_Aigen_am_Inn_003-01_0056`), 293 ground-truth baselines (red) and the page region (blue) | cBAD 2017 dataset v4, Zenodo 10.5281/zenodo.1491441, member `Test-Baseline Competition - Complex Documents/ABP_FirstTestCollection/M_Aigen_am_Inn_003-01_0056.jpg` and its `page/…xml`, by HTTP range request (2.7 MB fetched) | CC BY-SA 4.0 · https://zenodo.org/api/records/1491441 | cBAD 2017 dataset (Diem, Kleber, Fiel, Grüning, Gatos), Zenodo 10.5281/zenodo.1491441, CC BY-SA 4.0; overlay drawn | Resized with Pillow to 2000 px wide; overlay drawn; JPEG q88 |
| `cbad2017-abp-kraken-vs-gt.jpg` | 1400 × 1132 | The same ABP page with ground truth (blue) against the Kraken 7.2 stock model's baselines (red, 201 predicted for 293 in the ground truth); page score in our run P 0.9065, R 0.8459, F 0.8752 (`eval/complex.txt`) | This repository, `runs/20261128-experimenter-kraken-cbad2017/examples/complex__ABP_FirstTestCollection__M_Aigen_am_Inn_003-01_0056.jpg` (overlay written by `run.sh`); page from Zenodo 10.5281/zenodo.1491441 | CC BY-SA 4.0 (page) · https://zenodo.org/api/records/1491441; the overlay is our own output | Page: cBAD 2017 (Diem et al.), CC BY-SA 4.0; baselines: our run of Kraken 7.2 (red) against ground truth (blue) | None (file copied and renamed) |
| `fest-fig1-udiadstl-pages.jpg` | 941 × 930 | U-DIADS-TL: one page and its line ground truth for each of Latin 2, Latin 14396, Syriaque 341 | Zottin et al., arXiv 2509.12965, Fig. 1; copy of `presentations/dla-historical/figures/fest-fig1.jpg` | CC BY 4.0 · https://arxiv.org/abs/2509.12965 (licence link on the abstract page) | Zottin et al., FEST (ICDAR 2025), arXiv 2509.12965, Fig. 1, CC BY 4.0 · manuscripts BnF/Gallica | None here (renamed); the earlier deck converted it to JPEG |
| `fest-fig5-top3-qualitative.jpg` | 1541 × 1390 | FEST top three systems side by side: original, ground truth, **PERO** (winner, not trained on these pages), SRCB, CV-Group, on the three manuscripts | Zottin et al., arXiv 2509.12965, Fig. 5; copy of `presentations/dla-historical-2025-2026/figures/fest-fig5.jpg` (original: `https://arxiv.org/html/2509.12965v1/img/results.png`) | CC BY 4.0 · https://arxiv.org/abs/2509.12965 | Zottin et al., FEST (ICDAR 2025), arXiv 2509.12965, Fig. 5, CC BY 4.0 · manuscripts BnF/Gallica | None here (renamed); the earlier deck converted it to JPEG |
| `orli-fig1-architecture.png` | 2400 × 511 | Orli: backbone → hybrid encoder → memory → autoregressive decoder with a curve regression head that emits one baseline per step, in reading order | Kiessling, "End-to-End Text Line Detection and Ordering", 2026, Fig. 1 (p. 6 of the paper; p. 7 of the HAL PDF, which adds a cover page), https://inria.hal.science/hal-05641347v1 (`/file/orli.pdf`) | CC BY 4.0 · read on the HAL record page https://inria.hal.science/hal-05641347v1, on the PDF's cover page, and in the HAL API (`licence_s`). ⚑ The arXiv copy 2606.04166 is under the arXiv non-exclusive licence (https://arxiv.org/abs/2606.04166), so credit the HAL deposit | Kiessling 2026, Fig. 1, HAL hal-05641347, CC BY 4.0 | Page rendered with `pdftoppm` at 600 dpi, cropped to the figure, resized to 2400 px wide |
| `dhsegment-fig2-architecture.png` | 2400 × 1019 | dhSegment network as published: ResNet-50 contracting path, expanding path limited to 512 channels, colour legend for the operations | Ares Oliveira, Seguin, Kaplan, arXiv 1804.10371v2, Fig. 2 (p. 3), https://arxiv.org/pdf/1804.10371v2 | CC BY-SA 4.0 · https://arxiv.org/abs/1804.10371 (licence link on the abstract page). The historical deck redrew this figure (`dla-historical/figures/dhsegment-arch.png`, 3200 px wide, not copied) | Ares Oliveira, Seguin, Kaplan, dhSegment (ICFHR 2018), arXiv 1804.10371, Fig. 2, CC BY-SA 4.0 | Page rendered with `pdftoppm` at 400 dpi, cropped to the figure, resized to 2400 px wide |
| `dhsegment-fig4-cbad-complex-errors.jpg` | 2160 × 856 | dhSegment on three cBAD 2017 complex-track pages, ground truth green, prediction red: close lines merged (left, middle) and text detected on the neighbouring page (right) | Same paper, Fig. 4 (p. 4) | CC BY-SA 4.0 · https://arxiv.org/abs/1804.10371 | Ares Oliveira, Seguin, Kaplan, dhSegment (ICFHR 2018), arXiv 1804.10371, Fig. 4, CC BY-SA 4.0 · pages from cBAD 2017 | Page rendered with `pdftoppm` at 600 dpi, cropped to the figure; JPEG q90 |
| `docextractor-repo-demo-prediction.jpg` | 1107 × 745 | docExtractor's default network (trained on the synthetic SynDoc pages) applied to a real illuminated Greek manuscript page: text x-height in cyan, line borders in orange, illustrations in red | Official repository https://github.com/monniert/docExtractor, file `demo/preview.png` (README, "Demo"; the notebook `demo/demo.ipynb` loads the model tagged `default`) | MIT · https://github.com/monniert/docExtractor/blob/master/LICENSE (also GitHub API `license.spdx_id = MIT`). ⚑ The repository does not name the holder of the manuscript page; the paper (arXiv 2012.08191) is under the arXiv non-exclusive licence, so nothing was taken from it | Monnier and Aubry, docExtractor repository (github.com/monniert/docExtractor), demo output, MIT licence | Cropped to the output image (the file also shows notebook code); RGBA → JPEG q90 |
| `kraken-kiessling2020-fig1.png` | 1360 × 690 | kraken segmentation network (the BLLA segmenter behind the stock model of our run) | Kiessling, ICFHR 2020, Fig. 1, HAL hal-04442992; copy of `presentations/dla-historical/figures/kraken-kiessling2020-fig1.png` | CC BY 4.0 · credit checked in `presentations/dla-historical/README.md`; HAL API `licence_s` for hal-04442992 re-read today | Kiessling, ICFHR 2020, Fig. 1, HAL hal-04442992, CC BY 4.0 | None (file copied) |
| `arunet-stage1.png` | 2400 × 960 | ARU-Net stage I, redrawn | Redrawn for the historical deck after Grüning et al., arXiv 1802.03345, Figs. 3.2–3.4; copy of `presentations/dla-historical/figures/arunet-stage1.png` | Drawn for this project (the source figures are under the arXiv non-exclusive licence, https://arxiv.org/abs/1802.03345, so they are not reproduced) | Redrawn from Grüning et al. 2019, Figs. 3.2–3.4 | Resized from 3200 × 1280 with Pillow |
| `docufcn.png` | 2400 × 930 | Doc-UFCN, redrawn | Redrawn for the historical deck after Boillet et al. 2020, arXiv 2012.14163, Fig. 2c; copy of `presentations/dla-historical/figures/docufcn.png` | Drawn for this project (source under the arXiv non-exclusive licence, https://arxiv.org/abs/2012.14163) | Redrawn from Boillet et al. 2020, Fig. 2c | Resized from 3200 × 1240 with Pillow |
| `connectivity.png` | 1520 × 840 | False merge against false split, as penalised by the connectivity-aware loss | Drawn for the historical deck from Sterzinger et al., arXiv 2508.19162, Sec. 3.2; copy of `presentations/dla-historical/figures/connectivity.png` | Drawn for this project (the paper is CC BY-NC-SA 4.0, https://arxiv.org/abs/2508.19162, so its Fig. 2 is not reproduced) | Drawn from Sterzinger et al. 2025, Sec. 3.2 | None (file copied) |
| `chart-pixel-vs-object.png` | 1800 × 1040 | Pixel F1 against AP@0.5 for the same models | Drawn for the historical deck from Boillet et al. 2022, arXiv 2203.12346, Tabs. 4–5; copy of `presentations/dla-historical/figures/chart-pixel-vs-object.png` | Drawn for this project (numbers only; the paper's figures are not reusable, see fact sheet 4) | Drawn from Boillet et al. 2022, Tabs. 4–5 | None (file copied) |

Notes on the table:

- The existing Bentham page is from **Track B (complex), training split**; the new one is from Track A (simple), training split, same collection, made the same way (PAGE XML baselines in red, regions in blue, 1400 px high).
- Two page images were pulled from the cBAD archive, 4.9 MB in total; the zip's central directory and 30 small PAGE XML files (to choose the page) were also read by range request. Nothing else was downloaded from it.
- Pages inside the paper figures keep their holders' terms (FEST: BnF/Gallica; dhSegment Fig. 4: cBAD 2017, itself CC BY-SA 4.0; Orli Fig. 1 contains a thumbnail of a handwritten page whose source the figure does not name).
- CC BY-SA images (cBAD pages, dhSegment figures): the crops and overlays are adaptations, so the slides that carry them should state CC BY-SA 4.0.

## Not reusable: fact sheets

### 1. docExtractor: synthetic document generation (Fig. 1) and architecture (Fig. 2)

Monnier and Aubry, ICFHR 2020, arXiv 2012.08191v1. Licence: arXiv non-exclusive (https://arxiv.org/abs/2012.08191); the HAL deposit hal-03131070 carries only the HAL authorisation, not a CC licence (HAL API `licence_s`); the IEEE version is publisher copyright. The repository (MIT) contains no copy of either figure.

- **What the figures show.** Fig. 1 (p. 3): SynDoc pages beside their colour-coded ground truth (page background, paragraph, table, title, caption, floating word, image, drawing, glyph). Fig. 2 (p. 3): a U-Net-shaped network with a ResNet-18 encoder, feature maps from S to S/32.
- **Steps.**
  1. Pick a page background from 177 empty pages; optionally mirror it into a double page or paste it on one of 15 context images (Sec. III-A-1, p. 2).
  2. Draw a grid layout and fill each cell with an element: Wikipedia text in 5 layouts (caption, floating word, paragraph, table, title) rendered with one of 405 web fonts, a WikiArt image, a drawing, or a decorated glyph from 91 fonts (Sec. III-A-2, p. 2).
  3. Degrade: Gaussian blur, structured noise, and bleed-through made by overlaying a second grid of elements at low opacity (Sec. III-A-1, p. 2).
  4. Label: all text as x-height bands (no ascenders or descenders) with a border class around them; all graphics as one illustration class (Sec. III-A-3, pp. 2–3).
  5. Train the network on SynDoc only: ResNet-18 encoder with the conv2 max-pooling replaced by a stride-2 3×3 convolution, 5 upscaling blocks with deconvolutions and skip connections, a final per-pixel classifier (Sec. III-B-1 and Fig. 2, p. 3).
  6. Post-process: drop small connected components; for baselines, fit a line then a degree-5 polynomial to the bottom of each x-height component (Sec. III-B-2, p. 3).
- **Numbers to show.** SynDoc = 10k synthetic images (Sec. III-A, p. 2). Input resized to 1280 px on the larger side; inference 1.06 s per image on an RTX 2080 Ti (Sec. III-B-3, p. 3). cBAD 2017 F off the shelf 0.900 simple / 0.812 complex, fine-tuned 0.963 / 0.914 (Table I, p. 4).
- **Image that can stand in.** `docextractor-repo-demo-prediction.jpg` (output of the SynDoc-trained network on a real manuscript, from the MIT repository).

### 2. PERO ParseNet, the FEST 2025 winner: architecture (Fig. 3) and pipeline

Kodym and Hradiš, ICDAR 2021, arXiv 2102.11838v1. Licence: arXiv non-exclusive (https://arxiv.org/abs/2102.11838); no HAL deposit found; Springer version is publisher copyright. The PERO-OCR repository (BSD-3-Clause) contains no figure. The FEST report (CC BY 4.0) has no diagram of PERO's method; its Fig. 5 (saved above) shows PERO's output.

- **What the figure shows.** Fig. 3 (p. 4): the page at three scales through one shared detection U-Net, a smaller U-Net that weights the scales, and five output maps.
- **Steps.**
  1. Run the page at three scales through a detection U-Net with shared weights; upsample the two smaller outputs (Sec. 2.1, p. 3; Fig. 3, p. 4).
  2. A smaller U-Net predicts per-pixel scale weights; the five output channels are the weighted average: baseline, baseline endpoint, ascender height, descender height, text-block boundary (Sec. 2, p. 3; Sec. 2.1, pp. 3–4).
  3. Baselines: smooth, vertical non-maximum suppression, subtract the endpoint channel, threshold at 0.3, connected components (Sec. 2.2, p. 6).
  4. Line polygons: offset each baseline by the 75th percentile of the ascender and descender heights read along it (Sec. 2.3, p. 6).
  5. Cluster lines into text blocks using the block-boundary channel (Sec. 2.4, pp. 6–7).
  6. At FEST only: adaptive Gaussian thresholding inside each region, predicted baselines drawn onto the mask to bridge fragments, dilation, small components removed; the development pages tuned these parameters and were not used for training (Zottin et al., arXiv 2509.12965, Sec. 3, p. 8).
- **Numbers to show.** Detection U-Net with 32 initial features and 3 pooling steps, trained on 512 × 512 crops; inference scale set so the median ascender height is 12 px (Sec. 2.1, pp. 5–6). PERO layout dataset: 683 pages of print and handwriting, 456 train / 227 test; baseline F 0.927 on its test split (Sec. 4.2, p. 10; Table 2, p. 11). FEST Line IU 0.961 with no training on the target pages (Zottin et al., Table 2, p. 14).

### 3. Sterzinger et al.: connectivity-aware loss (Fig. 2)

Sterzinger, Lin, Sablatnig, ACPR 2025, arXiv 2508.19162v1. Licence: CC BY-NC-SA 4.0 (https://arxiv.org/abs/2508.19162), which the rules exclude. The code repository declares no licence.

- **What the figure shows.** Fig. 2 (p. 5): one Syriaque 341 patch, ground truth and prediction, then six panels with the penalised error in yellow for α ∈ {0.5, 1.0} and β ∈ {0, 0.5, 1}.
- **Steps.**
  1. Cut the page into 448 × 448 patches, with rotation of ±5° and shear of ±3° (Sec. 3.1, p. 4).
  2. Pre-train a UNet++ with a ResNet34 encoder using a pixel loss only (Dice; Sec. 3.1, p. 4; Sec. 3.2, p. 6).
  3. Fine-tune with the connectivity loss: find the predicted components that change the number of connected lines, either a false-positive bridge joining two ground-truth lines (false merge) or a false-negative gap breaking one line (false split), and add the pixel loss on those components (Eq. 1–2, Sec. 3.2, pp. 5–6).
  4. α balances pixel loss against the topological terms; β balances split against merge penalties. The paper uses α = 1 and β = 0, so only false merges are penalised (Sec. 3.2, p. 6).
  5. Predict overlapping patches and blend them with a 2D Gaussian weight to rebuild the page (Sec. 3.1, p. 4).
- **Numbers to show.** 3 training pages per manuscript (Sec. 4.1, p. 7). DIVA-HisDB baseline F1 87.65 → 89.79 with the loss, 95.58 with post-processing (Table 3, p. 12). U-DIADS-TL Line IoU 77.38 against 44.3 for the baseline (Table 4, p. 12).
- **Image that can stand in.** `connectivity.png` (drawn version).

### 4. Boillet et al. 2022: annotation conventions (Fig. 1) and pixel against object metrics (Fig. 5)

Boillet, Kermorvant, Paquet, IJDAR 2022, arXiv 2203.12346v2. Licence: arXiv non-exclusive (https://arxiv.org/abs/2203.12346); Crossref lists only the Springer TDM licence for doi 10.1007/s10032-022-00395-7 (https://api.crossref.org/works/10.1007/s10032-022-00395-7); the HAL deposit hal-03923710 carries only the HAL authorisation.

- **What the figures show.** Fig. 1 (p. 7): one page per dataset with its line polygons drawn, showing that collections annotate a "line" differently. Fig. 5 (p. 12): two predictions for the same page with equal IoU and F1, one with split, merged and missing lines and one with thicker but complete lines.
- **Steps for a redrawn "what is a line" slide.**
  1. Four conventions: polygons that include ascenders and descenders (AN-Index, Balsac, Bozen, BNPP, HOME, Horae); thin polygons that mostly exclude them (cBAD 2019, READ-Simple, READ-Complex); wide rectangles with much background (ScribbleLens); polygons that follow letter contours (DIVA-HisDB, and Alcar more coarsely) (Sec. 3.2.1, p. 7).
  2. Polygons of neighbouring lines can touch or overlap, and resizing the label image to the network input (768 px) merges more of them (Sec. 3.2.2, pp. 7–8; Fig. 2, p. 8).
  3. Unification: replace DIVA-HisDB polygons by their bounding rectangles; erode touching polygons by 1 px; split pairs that overlap by less than 20 %; keep pairs that overlap more (Sec. 3.3, p. 8).
- **Steps for a redrawn "pixel against object" slide.**
  1. Pixel metrics (IoU, F1) count pixels and ignore how many lines were found (Sec. 5.1.4, p. 11).
  2. Two predictions can tie on IoU and F1 while one merges, splits and misses lines (Fig. 5, p. 12).
  3. Object metric: pair predicted and ground-truth lines one to one by IoU, then compute precision, recall and AP at an IoU threshold, e.g. AP@.5 (Sec. 5.2, p. 12).
- **Numbers to show.** Generic Doc-UFCN on the unseen ScribbleLens: AP@.5 0.06 against 0.94 for the ScribbleLens-trained model (Table 5, p. 13), yet page CER 9.5 % against 25.2 % (Sec. 6.1.2, p. 16).
- **Image that can stand in.** `chart-pixel-vs-object.png` (drawn from Tabs. 4–5).

## Not found or not done

- docExtractor's own synthetic-page figure and architecture figure: not reusable (fact sheet 1). SynDoc pages could be generated with the MIT-licensed generator, but that needs its resource download (fonts, WikiArt), which was not attempted.
- No reusable diagram of the PERO method exists in the open sources checked (fact sheet 2).
- A printed-only historical page was not added: the ABP page already shows print and handwriting together. `presentations/dla-historical-2025-2026/figures/newspapers-fig1.jpg` (Mocaër et al., arXiv 2607.15082, CC BY 4.0) is available with a checked credit if a printed page is wanted.
