# E-B6-02 probe: grounding prompt on two general VLMs, 60 probe pages

No ground truth: parse rate, counts and times only. One A100 40 GB (GPU 2), greedy decoding. Parse 'ok' = the documented format parsed as a whole; 'salvaged' = elements recovered by regex from a broken / cut-off answer or another format (InternVL3: 'label: [box]' lines); boxes = after label mapping and duplicate removal. Seconds = generation wall time per page (batch time / batch size), model load excluded.

| Model | Pages | ok | salvaged | empty | unparsable / error | Hit token cap | Labels in list | Boxes median | mean | min | max | s / page median | max | Total s | Peak MiB (torch) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen2.5-VL-7B-Instruct | 60 | 35 | 25 | 0 | 0 | 24 | 100.0% | 24.0 | 30.33 | 1 | 122 | 24.96 | 135.311 | 3403.7 | 16858 |
| InternVL3-8B | 60 | 1 | 57 | 0 | 2 | 5 | 92.3% | 5.0 | 6.18 | 0 | 22 | 5.22 | 122.655 | 1267.1 | 21542 |

Median boxes per page by category:

| Model | paper | report | form | print | handwriting | drawing |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen2.5-VL-7B-Instruct | 24.5 | 34.5 | 51.5 | 8.5 | 3.5 | 6.0 |
| InternVL3-8B | 5.5 | 6.0 | 5.0 | 4.0 | 3.0 | 8.0 |

Median seconds per page by category:

| Model | paper | report | form | print | handwriting | drawing |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen2.5-VL-7B-Instruct | 23.65 | 77.68 | 119.18 | 19.19 | 4.82 | 12.45 |
| InternVL3-8B | 6.57 | 5.5 | 5.11 | 3.61 | 2.65 | 8.79 |

Mapped class totals over all pages:

- **Qwen2.5-VL-7B-Instruct**: text 866, title 685, abandon 163, table 63, figure 28, formula_caption 8, table_caption 4, figure_caption 3; synonyms used: none; unknown labels: none
- **InternVL3-8B**: text 118, title 61, abandon 47, figure 45, figure_caption 32, table 29, table_caption 25, table_footnote 12, formula_caption 1, isolate_formula 1; synonyms used: {'page_number': 1}; unknown labels: {'isolateate_formula': 45}

Pages with no box or a failed parse:

- Qwen2.5-VL-7B-Instruct: 0 boxes: none; unparsable/error: none
- InternVL3-8B: 0 boxes: paper-09-speech-title, form-03-irs-1099misc; unparsable/error: paper-09-speech-title, form-03-irs-1099misc
