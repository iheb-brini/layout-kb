# E-B0-04 tables

26 born-digital probe pages (10 papers, 10 reports, 6 blank forms). The PDF text layer (PyMuPDF, pdfplumber) against image-based layout (the E-B0-01 methods) on the probe images, which are the same pages rendered at 200 dpi. **PyMuPDF's text blocks are a reference, not ground truth**: they are whatever the PDF producer and PyMuPDF's grouping give.

## Per page

| Page | Words (PyMuPDF / pdfplumber) | Agree | Lines | Blocks | Image blocks | Tables (PyMuPDF / pdfplumber) | Text-like ink in words (outside image blocks) | Up-left jumps | tau(stream, y-x) | tau(stream, XY-cut) |
| --- | --- | ---: | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| form-01-irs-1040 | 1157 / 1154 | 1.00 | 513 / 81 | 66 | 0 | 4 / 9 | 0.961 (0.961) | 0 | 0.971 | - (1 region) |
| form-02-irs-1065-balance | 764 / 764 | 1.00 | 413 / 61 | 26 | 0 | 2 / 3 | 0.992 (0.992) | 1 | 0.883 | - (1 region) |
| form-03-irs-1099misc | 241 / 241 | 1.00 | 96 / 35 | 57 | 0 | 1 / 1 | 0.977 (0.977) | 2 | 0.397 | - (1 region) |
| form-04-irs-941 | 625 / 625 | 1.00 | 226 / 66 | 43 | 0 | 0 / 2 | 0.959 (0.959) | 0 | 0.942 | 0.766 |
| form-05-gsa-sf1449 | 411 / 411 | 1.00 | 122 / 45 | 57 | 1 | 1 / 7 | 0.971 (0.971) | 4 | 0.274 | 0.294 |
| form-06-gsa-sf95 | 391 / 391 | 1.00 | 60 / 35 | 29 | 0 | 1 / 1 | 0.997 (0.997) | 1 | 0.729 | 0.713 |
| paper-01-hep-table | 546 / 262 | 0.36 | 104 / 110 | 36 | 0 | 1 / 1 | 0.993 (0.993) | 0 | 0.94 | 0.555 |
| paper-02-astro-figure-table | 611 / 270 | 0.41 | 85 / 54 | 13 | 7 | 0 / 0 | 0.950 (0.950) | 0 | 1.0 | 0.934 |
| paper-03-ml-title | 712 / 712 | 1.00 | 76 / 52 | 22 | 0 | 1 / 1 | 1.000 (1.000) | 1 | 0.792 | 0.822 |
| paper-04-nlp-charts | 479 / 480 | 1.00 | 62 / 50 | 10 | 2 | 0 / 0 | 0.931 (1.000) | 0 | 0.556 | 0.966 |
| paper-05-math-diagram | 354 / 279 | 0.74 | 52 / 41 | 29 | 0 | 0 / 0 | 0.996 (0.996) | 3 | 0.64 | 0.831 |
| paper-06-condmat-text | 352 / 348 | 0.99 | 27 / 28 | 27 | 0 | 0 / 0 | 1.000 (1.000) | 0 | 1.0 | 1.0 |
| paper-07-stats-formulas | 358 / 340 | 0.70 | 85 / 62 | 64 | 0 | 0 / 0 | 0.991 (0.991) | 0 | 0.908 | 0.881 |
| paper-08-engineering-photos | 594 / 395 | 0.63 | 112 / 54 | 28 | 4 | 0 / 0 | 0.845 (1.000) | 0 | 0.783 | 0.901 |
| paper-09-speech-title | 780 / 687 | 0.88 | 101 / 94 | 19 | 0 | 0 / 0 | 1.000 (1.000) | 1 | 0.579 | 0.784 |
| paper-10-economics-table | 292 / 292 | 1.00 | 45 / 32 | 44 | 0 | 1 / 1 | 1.000 (1.000) | 1 | 0.852 | 0.657 |
| report-01-gao-ratings | 123 / 124 | 1.00 | 40 / 33 | 24 | 80 | 0 / 0 | 0.926 (1.000) | 0 | 0.993 | 0.289 |
| report-02-nist-table-text | 380 / 290 | 0.76 | 55 / 41 | 15 | 0 | 0 / 0 | 1.000 (1.000) | 1 | 0.829 | 0.773 |
| report-03-usgs-factsheet | 429 / 429 | 1.00 | 90 / 49 | 19 | 4 | 0 / 0 | 0.667 (0.888) | 2 | 0.766 | 0.831 |
| report-04-usgs-commodity | 443 / 444 | 1.00 | 140 / 51 | 17 | 0 | 0 / 0 | 1.000 (1.000) | 0 | 0.544 | 0.416 |
| report-05-eia-charts | 404 / 302 | 0.99 | 236 / 106 | 134 | 7 | 2 / 7 | 0.875 (0.907) | 10 | 0.636 | - (1 region) |
| report-06-eia-landscape-table | 289 / 289 | 1.00 | 96 / 31 | 29 | 0 | 1 / 1 | 0.951 (0.951) | 1 | 0.867 | 0.007 |
| report-07-fed-tables | 420 / 417 | 0.99 | 99 / 63 | 65 | 0 | 2 / 2 | 0.998 (0.998) | 0 | 0.395 | -0.126 |
| report-08-cdc-brief | 398 / 403 | 1.00 | 80 / 65 | 41 | 0 | 0 / 6 | 0.986 (0.986) | 7 | 0.273 | 0.488 |
| report-09-epa-uncertainty | 551 / 582 | 1.00 | 178 / 70 | 39 | 0 | 0 / 0 | 1.000 (1.000) | 0 | 0.892 | 0.601 |
| report-10-fs-barcharts | 276 / 272 | 0.99 | 142 / 73 | 97 | 0 | 1 / 5 | 0.984 (0.984) | 0 | 0.825 | 0.617 |

`Agree`: share of PyMuPDF words whose box and a pdfplumber word's box hold each other's centre. `Text-like ink in words`: share of the page's ink in components no taller than 3 h and no wider than 15 h that lies inside a PyMuPDF word box (+2 px). `Up-left jumps`: consecutive text lines in content order where the next starts more than 2 line heights higher and further left. tau: Kendall tau-b between content order of text blocks and a top-to-bottom sort, or the XY-cut (`noframe`) order of the region holding each block.

## Image-based methods against the PyMuPDF text blocks

E-B0-02's measures (`regionscore.py`), foreground = the page's Sauvola ink; references = PyMuPDF text blocks; a region with half or more of its ink outside every text block is ignored. `docstrum-lines` scores Docstrum's text lines against PyMuPDF's lines.

### Setting `raw`

| Method | Regions / blocks (median ratio) | Pages within 1.5x | Spearman | Pixel P | Pixel R | Pixel F1 | Obj. F1 @0.5 | Split blocks | Merged blocks | Side-by-side merges / page (multi-col / other) | Ignored |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| xycut | 0.28 | 6 | -0.39 | 0.409 | 0.974 | 0.576 | 0.274 | 4.6% | 83.1% | 0.6 / 1.6 | 16 |
| rlsa | 1.65 | 6 | -0.36 | 0.637 | 0.550 | 0.590 | 0.241 | 36.4% | 65.4% | 0.7 / 6.3 | 188 |
| docstrum | 1.29 | 15 | 0.37 | 0.529 | 0.896 | 0.665 | 0.411 | 62.5% | 74.3% | 1.6 / 5.8 | 594 |
| voronoi | 1.29 | 9 | 0.30 | 0.475 | 0.963 | 0.636 | 0.395 | 47.7% | 85.4% | 0.4 / 2.3 | 108 |
| whitespace | 0.22 | 6 | -0.29 | 0.394 | 0.990 | 0.564 | 0.266 | 2.0% | 85.7% | 0.9 / 1.4 | 12 |
| docstrum-lines | 1.24 | 16 | 0.50 | 0.958 | 0.931 | 0.944 | 0.764 | 14.1% | 22.5% | 0.6 / 6.9 | 2117 |

### Setting `noframe`

| Method | Regions / blocks (median ratio) | Pages within 1.5x | Spearman | Pixel P | Pixel R | Pixel F1 | Obj. F1 @0.5 | Split blocks | Merged blocks | Side-by-side merges / page (multi-col / other) | Ignored |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: |
| xycut | 0.42 | 7 | -0.28 | 0.444 | 0.968 | 0.609 | 0.313 | 6.5% | 79.5% | 0.6 / 1.7 | 17 |
| rlsa | 1.83 | 7 | -0.35 | 0.685 | 0.524 | 0.594 | 0.259 | 39.7% | 60.8% | 0.7 / 6.9 | 191 |
| docstrum | 1.27 | 15 | 0.38 | 0.556 | 0.884 | 0.683 | 0.412 | 56.4% | 69.9% | 1.6 / 5.7 | 594 |
| voronoi | 1.29 | 9 | 0.30 | 0.501 | 0.944 | 0.655 | 0.393 | 43.9% | 80.4% | 0.4 / 2.3 | 108 |
| whitespace | 0.27 | 6 | -0.24 | 0.422 | 0.985 | 0.591 | 0.290 | 2.6% | 84.7% | 0.9 / 1.8 | 12 |
| docstrum-lines | 1.24 | 16 | 0.50 | 0.958 | 0.931 | 0.944 | 0.764 | 14.1% | 22.5% | 0.6 / 6.9 | 2117 |

## Tables

Pages whose manifest features (or name) mention a table: 10 (paper-01-hep-table, paper-02-astro-figure-table, paper-08-engineering-photos, paper-10-economics-table, report-01-gao-ratings, report-02-nist-table-text, report-04-usgs-commodity, report-06-eia-landscape-table, report-07-fed-tables, report-09-epa-uncertainty).

| Library | Tables found | On pages | Manifest table pages found | Matched by the other library (IoU >= 0.5) |
| --- | ---: | ---: | ---: | ---: |
| pymupdf | 18 | 12 | 4 of 10 | 15 |
| pdfplumber | 47 | 14 | 4 of 10 | 15 |

Regions per PyMuPDF table (`noframe`, median, regions with half their box inside): xycut 0.5, rlsa 3.5, docstrum 24.0, voronoi 17.5, whitespace 0.5. Tables with a region straddling the edge: xycut 9, rlsa 4, docstrum 7, voronoi 8, whitespace 10 (of 18).

