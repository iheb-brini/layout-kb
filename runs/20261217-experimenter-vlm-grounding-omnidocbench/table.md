# E-B6-02: grounding prompt on general VLMs, OmniDocBench v1.5 layout

Official toolkit v1_5 (59b103c4) detection_eval, COCODet; values in % (fractions x 100). Pages scored: 400. VLM boxes all have score 1.0 (no confidence), like MinerU2.5 and dots.ocr; PaddleOCR-VL and GLM-OCR keep detector scores. 'order score' rows: same boxes, score 1/(1+output index) (sensitivity only).

## Layout mAP and per-class AP (same pages)

| Method | mAP | AP50 | AP75 | title | text | abandon | figure | figure_caption | table | table_caption | table_footnote | isolate_formula | formula_caption |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Qwen2.5-VL-7B-Instruct** (E-B6-02) | 3.5 | 5.4 | 3.6 | 3.3 | 0.6 | 0.1 | 7.0 | 0.7 | 16.8 | 2.9 | 0.0 | 3.6 | 0.1 |
| **InternVL3-8B** (E-B6-02) | 0.2 | 0.8 | 0.1 | 0.4 | 0.2 | 0.0 | 0.9 | 0.0 | 0.9 | 0.0 | 0.0 | 0.0 | 0.0 |
| Qwen2.5-VL-7B-Instruct, order score (sensitivity) | 3.9 | 6.1 | 3.8 | 3.9 | 1.6 | 0.2 | 8.2 | 1.0 | 18.1 | 1.9 | 0.0 | 3.6 | 0.1 |
| InternVL3-8B, order score (sensitivity) | 0.4 | 1.1 | 0.2 | 0.4 | 0.5 | 0.0 | 1.5 | 0.0 | 1.3 | 0.0 | 0.0 | 0.0 | 0.0 |
| PaddleOCR-VL (PP-DocLayoutV2) (E-B6-01, same pages) | 46.9 | 58.9 | 51.3 | 43.9 | 69.9 | 32.1 | 65.1 | 20.2 | 89.8 | 23.2 | 48.3 | 62.9 | 14.1 |
| GLM-OCR (PP-DocLayoutV3) (E-B6-01, same pages) | 48.5 | 60.1 | 53.0 | 48.3 | 69.7 | 35.7 | 66.7 | 20.2 | 91.2 | 24.0 | 52.1 | 63.3 | 13.6 |
| MinerU2.5 Stage I (E-B6-01, same pages) | 37.1 | 48.5 | 41.0 | 40.9 | 42.0 | 26.9 | 51.6 | 27.7 | 74.5 | 36.7 | 44.3 | 26.4 | 0.0 |
| dots.ocr layout prompt (E-B6-01, same pages) | 37.6 | 48.5 | 41.2 | 43.5 | 48.3 | 28.5 | 59.6 | 33.2 | 79.5 | 39.9 | 0.0 | 43.8 | 0.0 |

E-B6-01 parsers on all 1355 pages (results.csv rows r-0393 to r-0400), for reference:

| Parser | mAP | AP50 |
| --- | ---: | ---: |
| PaddleOCR-VL (PP-DocLayoutV2) | 49.9 | 62.8 |
| GLM-OCR (PP-DocLayoutV3) | 51.2 | 64.4 |
| MinerU2.5 Stage I | 37.7 | 48.8 |
| dots.ocr layout prompt | 38.9 | 49.5 |

## Parsing and runtime

| Model | Pages | ok | salvaged | empty | unparsable / error | Hit token cap | Labels in list | Boxes / page (median) | mean | s / page (mean) | GPU-s total | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen2.5-VL-7B-Instruct | 400 | 281 | 119 | 0 | 0 | 118 | 99.7% | 20.0 | 29.23 | 50.75 | 20300.8 | 17833 |
| InternVL3-8B | 400 | 7 | 335 | 0 | 58 | 38 | 95.2% | 5.0 | 7.74 | 23.44 | 9377.2 | 21591 |

## mAP by data_source

| Model | PPT2PDF | academic_literature | book | colorful_textbook | exam_paper | magazine | newspaper | note | research_report |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen2.5-VL-7B-Instruct | 6.7 (71) | 6.4 (38) | 11.5 (52) | 5.6 (41) | 6.8 (54) | 3.6 (41) | 0.1 (45) | 2.5 (34) | 3.8 (24) |
| InternVL3-8B | 0.6 (71) | 0.1 (38) | 0.9 (52) | 0.7 (41) | 0.4 (54) | 1.3 (41) | 0.1 (45) | 0.6 (34) | 0.7 (24) |
