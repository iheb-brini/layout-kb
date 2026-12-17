# E-B6-01 probe: four VLM parsers on the 60 probe pages

No ground truth: counts and times only, nothing is scored. Batch size 1, one A100-SXM4 40 GB per parser (GPU 1 for PaddleOCR-VL, MinerU2.5, GLM-OCR; GPU 5 for dots.ocr, same model). Seconds = wall time of one page excluding model load. Peak VRAM = highest GPU memory of the parser process (nvidia-smi, sampled every ~0.1 s; includes CUDA context and allocator cache).

| Parser | Pages ok | Failed | 0 boxes | s / page (median) | s / page (max) | Total s | Peak VRAM MiB | Boxes (median) | Min | Max | Reading order |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PaddleOCR-VL | 60 | 0 | 1 | 39.02 | 369.228 | 4283.1 | 15156 | 11.5 | 0 | 186 | 44 pages |
| MinerU2.5 | 60 | 0 | 0 | 7.7 | 131.147 | 675.2 | 3226 | 12.0 | 1 | 273 | 60 pages |
| GLM-OCR | 60 | 0 | 0 | 0.13 | 1.093 | 10.4 | 1550 | 8.5 | 1 | 155 | 60 pages |
| dots.ocr | 60 | 0 | 0 | 13.52 | 189.685 | 1463.5 | 11476 | 14.0 | 2 | 210 | 60 pages |

Median boxes per page by category:

| Parser | paper | report | form | print | handwriting | drawing |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PaddleOCR-VL | 18.5 | 13.5 | 6.0 | 18.0 | 3.0 | 8.5 |
| MinerU2.5 | 12.5 | 13.0 | 9.5 | 22.5 | 4.5 | 14.0 |
| GLM-OCR | 13.0 | 12.5 | 4.0 | 16.5 | 3.0 | 12.0 |
| dots.ocr | 13.5 | 11.0 | 25.5 | 30.5 | 7.5 | 12.5 |

Median seconds per page by category:

| Parser | paper | report | form | print | handwriting | drawing |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PaddleOCR-VL | 43.05 | 26.44 | 59.95 | 123.98 | 95.41 | 5.5 |
| MinerU2.5 | 10.07 | 6.75 | 4.94 | 11.16 | 2.45 | 7.08 |
| GLM-OCR | 0.14 | 0.14 | 0.14 | 0.15 | 0.12 | 0.13 |
| dots.ocr | 12.77 | 11.16 | 23.95 | 28.33 | 8.41 | 13.01 |

Label totals over all pages (raw parser labels):

- **PaddleOCR-VL**: text 513, inline_formula 204, paragraph_title 69, image 44, figure_title 37, header 33, doc_title 30, table 26, number 23, vision_footnote 20, chart 15, footer 13, aside_text 7, footnote 7, display_formula 6, formula_number 6, abstract 3, seal 2, footer_image 2
- **MinerU2.5**: text 763, image 101, title 99, image_caption 59, header 58, footer 37, equation 31, page_number 28, table 27, list 26, table_caption 12, table_footnote 12, image_footnote 10, aside_text 8, page_footnote 5, equation_block 4
- **GLM-OCR**: text 411, image 102, paragraph_title 86, figure_title 37, vision_footnote 32, header 30, table 28, number 27, doc_title 21, footer 16, chart 16, aside_text 11, footnote 7, display_formula 6, formula_number 6, abstract 4, header_image 3, footer_image 1
- **dots.ocr**: Text 1056, Picture 167, Page-footer 61, List-item 58, Section-header 49, Page-header 45, Caption 34, Table 29, Title 18, Footnote 17, Formula 6

Pages with 0 boxes or failed:

- PaddleOCR-VL: 0 boxes: drawing-08-steam-engine; failed: none
- MinerU2.5: 0 boxes: none; failed: none
- GLM-OCR: 0 boxes: none; failed: none
- dots.ocr: 0 boxes: none; failed: none
  - dots.ocr answers salvaged by regex (malformed or truncated JSON): none; hit the 8192-token cap: none
