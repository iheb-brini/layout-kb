# B4 Reading order — index

**Status:** in progress (cards and runs exist ahead of the Phase 2 schedule) · **Scheduled:** Phase 2 (Apr-Jun 2027) · **Maintained by:** curator · **Last curate:** L-000207, 2026-12-19

## Scope

- Covers: Rule-based ordering, LayoutReader, graph/relation models
- Datasets to start from: ReadingBank, OmniDocBench
- Metrics: Edit distance, BLEU, Kendall's tau
- Source: HANDOVER.md section 3. Out-of-scope topics: section 2.

## Cards

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 9 | 8 | 1 | 0 | 0 |
| dataset | 6 | 6 | 0 | 0 | 0 |
| method | 9 | 8 | 1 | 0 | 0 |
| concept | 0 | 0 | 0 | 0 | 0 |
| metric | 8 | 5 | 3 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |
| **total** | **32** | **27** | **5** | **0** | **0** |

Cards whose `blocks` include B4 (some are shared with B1, B3, B6, B7):

**Papers**
- `paper/arxiv-2108.11591` LayoutReader (EMNLP 2021) — verified
- `paper/arxiv-2412.07626` OmniDocBench (CVPR 2025) — found
- `paper/arxiv-2503.16664` TextBite — found
- `paper/arxiv-2509.22186` MinerU2.5 — found
- `paper/arxiv-2606.04166` Orli, end-to-end text line detection and ordering — found
- `paper/arxiv-2607.00596` reading order in historical Armenian newspapers with LLMs — found
- `paper/arxiv-2607.15082` hierarchical structure of newspaper images (Tiramisu, Finlam La Liberté) — found
- `paper/arxiv-2608.26921` AraMS-28k — found
- `paper/doi-10-1093-biomet-30-1-2-81` Kendall 1938, "A New Measure of Rank Correlation" — found

**Datasets**
- `dataset/readingbank` — found (verification L-000207: sourced lines hold; unsourced local measurements moved to the card's Open questions)
- `dataset/textbite`, `dataset/hyepress-ro`, `dataset/finlam-la-liberte`, `dataset/arams-28k`, `dataset/orli-composite-corpus` — found

**Methods**
- `method/layoutreader` — verified
- `method/orli`, `method/tiramisu`, `method/finlam-bottom-up-pipeline`, `method/sd-generative-llm`, `method/textbite-gnn`, `method/textbite-transformer`, `method/pp-doclayoutv2`, `method/mineru2-5` — found

**Metrics**
- `metric/reading-order-edit-distance`, `metric/reading-order-bleu`, `metric/average-relative-distance` — verified
- `metric/kendall-tau`, `metric/pixel-rand-index`, `metric/matched-line-coverage`, `metric/article-separation-f1`, `metric/count-jaccard-index` — found

**Concepts, code:** none yet. Code cards proposed: OmniDocBench toolkit, microsoft/unilm layoutreader, DCGM/textbite-dataset (accepted by L-000207).

## Coverage (datasets × methods)

Rows of `results/results.csv` whose metric is a reading-order or logical-structure metric (`reading-order-edit-distance`, `reading-order-bleu`, `average-relative-distance`, `kendall-tau`, `kendall-tau-distance`, `spearman-footrule`, `kendall-tau-b-pixel-vs-object`, `pixel-rand-index`, `matched-line-coverage`, `article-separation-f1`, `count-jaccard-index`), counted on 2026-12-19 after the L-000207 merge (up to r-1493).

Rows: 251 (180 reported, 71 reproduced)

| Dataset | Method | Reported | Reproduced | Metrics |
| --- | --- | ---: | ---: | --- |
| dataset/arams-28k | method/column-aware-order | 0 | 2 | kendall-tau, reading-order-edit-distance |
| dataset/arams-28k | method/e-b3-07-line-configs | 0 | 1 | kendall-tau-b-pixel-vs-object |
| dataset/arams-28k | method/layoutreader | 0 | 4 | kendall-tau, reading-order-edit-distance |
| dataset/arams-28k | method/top-to-bottom-order | 0 | 2 | kendall-tau, reading-order-edit-distance |
| dataset/arams-28k | method/xy-cut | 0 | 2 | kendall-tau, reading-order-edit-distance |
| dataset/badam | method/e-b3-07-line-configs | 0 | 1 | kendall-tau-b-pixel-vs-object |
| dataset/cbad-2019 | method/orli | 1 | 0 | matched-line-coverage |
| dataset/diva-hisdb | method/e-b7-04-line-configs | 0 | 3 | kendall-tau-b-pixel-vs-object |
| dataset/diva-hisdb | method/e-b7-04-region-configs | 0 | 3 | kendall-tau-b-pixel-vs-object |
| dataset/fcr | method/orli | 1 | 0 | kendall-tau |
| dataset/finlam-la-liberte | method/finlam-bottom-up-pipeline | 4 | 0 | article-separation-f1, count-jaccard-index, reading-order-bleu |
| dataset/finlam-la-liberte | method/tiramisu | 4 | 0 | article-separation-f1, count-jaccard-index, reading-order-bleu |
| dataset/hyepress-ro | method/eclair | 1 | 0 | kendall-tau-distance |
| dataset/hyepress-ro | method/global-topological-sort | 1 | 0 | kendall-tau-distance |
| dataset/hyepress-ro | method/sd-generative-llm | 7 | 0 | kendall-tau-distance, spearman-footrule |
| dataset/hyepress-ro | method/sd-lts | 1 | 0 | kendall-tau-distance |
| dataset/hyepress-ro | method/whitespace-detection-lts | 1 | 0 | kendall-tau-distance |
| dataset/muharaf | method/e-b3-07-line-configs | 0 | 1 | kendall-tau-b-pixel-vs-object |
| dataset/ocr-d-layout-gt-dta | method/column-aware-order | 0 | 4 | kendall-tau, reading-order-edit-distance |
| dataset/ocr-d-layout-gt-dta | method/layoutreader | 0 | 4 | kendall-tau, reading-order-edit-distance |
| dataset/ocr-d-layout-gt-dta | method/paddleocr-vl | 0 | 2 | kendall-tau, reading-order-edit-distance |
| dataset/ocr-d-layout-gt-dta | method/top-to-bottom-order | 0 | 4 | kendall-tau, reading-order-edit-distance |
| dataset/ocr-d-layout-gt-dta | method/xy-cut | 0 | 2 | kendall-tau, reading-order-edit-distance |
| dataset/ohg | method/orli | 1 | 0 | kendall-tau |
| dataset/omnidocbench | method/dots-ocr | 2 | 0 | reading-order-edit-distance |
| dataset/omnidocbench | method/mineru2-5 | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-0 | method/got-ocr | 6 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-0 | method/gpt-4o | 6 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-0 | method/internvl2-76b | 6 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-0 | method/marker | 6 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-0 | method/mathpix | 6 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-0 | method/mineru | 6 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-0 | method/nougat | 6 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-0 | method/paddleocr-vl | 2 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-0 | method/qwen2-vl-72b | 6 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/column-aware-order | 0 | 3 | kendall-tau, reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/deepseek-ocr | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/deepseek-ocr-2 | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/dolphin | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/dolphin-1-5 | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/dots-ocr | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/firered-ocr | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/gemini-2-5-pro | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/gemini-3-0-pro | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/glm-ocr | 2 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/gpt-4o | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/gpt-5-2 | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/internvl3-5-241b | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/internvl3-76b | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/mineru2-5 | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/mineru2-vlm | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/mistral-ocr | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/monkeyocr-3b | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/monkeyocr-pro-1-2b | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/monkeyocr-pro-3b | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/nanonets-ocr-s | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/ocrflux-3b | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/ocrverse | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/olmocr-7b | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/paddleocr-vl | 2 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/paddleocr-vl-1-5 | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/points-reader | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/qwen2-5-vl-72b | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/qwen3-vl-235b | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/qwen3-vl-2b | 1 | 0 | reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/top-to-bottom-order | 0 | 3 | kendall-tau, reading-order-edit-distance |
| dataset/omnidocbench-v1-5 | method/xy-cut | 0 | 3 | kendall-tau, reading-order-edit-distance |
| dataset/read-abp | method/orli | 3 | 0 | kendall-tau, matched-line-coverage |
| dataset/readingbank | method/commercial-ocr-unnamed | 2 | 0 | average-relative-distance, reading-order-bleu |
| dataset/readingbank | method/layoutreader | 52 | 8 | average-relative-distance, reading-order-bleu |
| dataset/readingbank | method/tesseract-ocr | 2 | 0 | average-relative-distance, reading-order-bleu |
| dataset/readingbank | method/top-to-bottom-order | 6 | 4 | average-relative-distance, reading-order-bleu |
| dataset/textbite | method/column-aware-order | 0 | 4 | kendall-tau, reading-order-edit-distance |
| dataset/textbite | method/layoutreader | 0 | 4 | kendall-tau, reading-order-edit-distance |
| dataset/textbite | method/paddleocr-vl | 0 | 2 | kendall-tau, reading-order-edit-distance |
| dataset/textbite | method/textbite-gnn | 1 | 0 | pixel-rand-index |
| dataset/textbite | method/textbite-transformer | 6 | 0 | pixel-rand-index |
| dataset/textbite | method/top-to-bottom-order | 0 | 2 | kendall-tau, reading-order-edit-distance |
| dataset/textbite | method/xy-cut | 0 | 2 | kendall-tau, reading-order-edit-distance |
| dataset/textbite | method/yolov11 | 1 | 0 | pixel-rand-index |
| dataset/vml-ahte | method/e-b3-07-line-configs | 0 | 1 | kendall-tau-b-pixel-vs-object |
| dataset/xdocparse | method/dots-ocr | 1 | 0 | reading-order-edit-distance |

Reported and reproduced side by side on the same dataset: ReadingBank (LayoutReader, top-to-bottom heuristic: run 20261217-experimenter-layoutreader-readingbank reproduces Table 2 exactly, BLEU 0.9819 and ARD 1.745 vs 0.9819 / 1.75). OmniDocBench v1.5 has reported parser rows and reproduced rule rows, but under different inputs (parsers end to end, rules on ground-truth blocks), so they are not a reproduction of each other.

## Leads

- Queue (open, B4): L-000174 (primary source for `method/top-to-bottom-order`), L-000177 (`dataset/ocr-d-layout-gt-dta`), L-000182 (`method/column-aware-order`).
- L-000207 ranked 16 inbox proposals: 14 accepted, 2 dead (`leads/curated/L-000207.jsonl`; log `logs/curator/L-000207.md`).
- Legacy leads staged in `legacy/leads/B4/`: 3. `legacy-B4-textbite` was released individually and done as L-000029. Still staged: `legacy-B4-layoutreader-pre-training-of-text-and-layout` (the paper is now carded: when released it is a duplicate) and `legacy-B4-churro-ds` (scope unsure).
- Legacy documents that bear on this block as a whole (hints only, HANDOVER rule 7.11): `legacy/docs/03_reading_order/reading_order_notes.md`

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 20 | 9 | 4 | 5 | 0 |

- L-000029 (TextBite, hint `legacy/library/topics/02_layout_analysis/datasets/textbite.md`): 20 rows in `logs/scout/L-000029.md`; 2 more rows have the verdict "not in legacy (nothing to compare)" and are counted in "claims checked" only. Disagreements include the legacy description "Czech historical newspaper dataset" (the paper describes newspapers, periodicals, books, dictionaries and 1,103 handwritten pages).
- `params.covers` of L-000029 (`dataset: TextBite`) produced `dataset/textbite`: no uncovered entry.
- `legacy/mapping.csv` rows with `action: hold` for B4: **none**.

## Open questions

1. **Dataset slug split for OmniDocBench.** Rows use three slugs: `dataset/omnidocbench` (r-0009, r-0057, r-0058), `dataset/omnidocbench-v1-0` and `dataset/omnidocbench-v1-5`; no dataset card exists for any of them. r-0009 says 1,355 pages (v1.5 size); r-0057/r-0058 give EN/ZH columns (the v1.0 layout). Rows are never overwritten, so the owner should decide whether a curator note or a dataset card per version settles it.
2. **Slugs in B4 rows without a card:** `method/top-to-bottom-order` (21 rows), `dataset/ocr-d-layout-gt-dta` (16), `method/column-aware-order` (13), `metric/kendall-tau-b-pixel-vs-object` (10), `metric/kendall-tau-distance` (9), `method/xy-cut` (9; only `concept/xy-cut` exists), `metric/spearman-footrule` (2), `method/eclair` (1), and the parser slugs of the OmniDocBench Table 2 rows (MinerU, Marker, Mathpix, GOT-OCR, Nougat, GPT-4o, Qwen2-VL-72B, InternVL2-76B). Three have queued leads (L-000174, L-000177, L-000182); `kendall-tau-distance` and `spearman-footrule` should come from the Quirós & Vidal 2022 lead accepted by L-000207.
3. **Which Edit_dist aggregate** (`ALL_page_avg`, `edit_whole`, `edit_sample_avg`) is the OmniDocBench "Read Order Edit" number (card `metric/reading-order-edit-distance`, open question). The accepted OmniDocBench code lead should settle it.
4. **ReadingBank local measurements** (per-file row counts, 37,878 source documents, max 502 words per page) have no stats file or run in the repository (card `dataset/readingbank`, Open questions).
5. **ReadingBank Table 2 tokenisation:** run 20261217-experimenter-layoutreader-readingbank finds that the paper's heuristic row uses whitespace words and the model rows BERT-uncased tokens. This is a finding of our run, not a statement in the paper.
6. **LayoutReader Tables 5-6:** encoder variant, page count and split of the text-line adaptation are not stated in the paper (r-1434 to r-1445 say `unstated`); the commercial OCR is not named.
7. **TextBite version:** v1.0.1 (Zenodo 15113923, in `resources/storage.csv`) vs v1.0.2 (15746283, used by E-B4-03); the data archives differ and Zenodo gives no change note. The dataset agent must pick one in the accepted download lead.
8. **HYEpress-RO** has no licence (rule 7.5); its download lead was accepted at priority 3 and will block without an owner decision.
9. **Disagreements > 1 point:** none found in this merge. The 60 new rows (r-1434 to r-1493) share no method + dataset + split + metric key with earlier rows.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | max hop 2 (queue and accepted proposals) |
| Papers carded | ≤ 150 | 9 |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | 0.17 GB recorded for B4 (ReadingBank test split on the server). TextBite (12.0 GB), OCR-D-LAYOUT-GT-DTA, AraMS-28k and OmniDocBench copies used by E-B4 runs are not recorded in B4 dataset cards (TextBite card: no local copy) |
| GPU | ≤ 40 GPU-h total, ≤ 6 h per run | **about 31.1 GPU-h (78 %)**: E-B4-03 PaddleOCR-VL on TextBite 9.06 (owner-approved over 6 h, 2026-11-29), on OCR-D DTA 2.20 + 17.11 (sample + all pages, 19.3), E-B4-02 LayoutReader on ReadingBank about 2.4 + 0.15 smoke, LayoutReader historical runs < 0.2 in total. Source: `notes.md` of each run. The 2026-11-29 OCR-D run records no runtime |

**Budget warning:** GPU use is about 78 % of the B4 default. At 80 % (32 GPU-h) HANDOVER rule 7.7 requires a `blocked` note and no new GPU leads. The owner should confirm or raise the B4 GPU budget before more E-B4 GPU runs.
