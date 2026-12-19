# B6 Layout inside VLM parsers — index

**Status:** not opened by the owner (scheduled for Phase 3, Jul-Sep 2027), but it already has cards, runs and queued leads. · **Maintained by:** curator · **Last curated:** 2026-12-19 (L-000455)

## Scope

- Covers: the layout stage of PaddleOCR-VL, MinerU, GLM-OCR and dots.ocr, and grounding prompts for general VLMs.
- Datasets to start from: the OmniDocBench layout subset.
- Metrics: mAP and the end-to-end score.
- Source: HANDOVER.md section 3. Out-of-scope topics are in section 2: text, formula and table recognition are noted only, never expanded.

## Cards (28 with B6 in `blocks`)

| Type | Count | found | verified | reproduced | dead |
| --- | ---: | ---: | ---: | ---: | ---: |
| paper | 10 | 9 | 1 | 0 | 0 |
| dataset | 2 | 0 | 2 | 0 | 0 |
| method | 9 | 2 | 7 | 0 | 0 |
| concept | 1 | 1 | 0 | 0 | 0 |
| metric | 6 | 1 | 5 | 0 | 0 |
| code | 0 | 0 | 0 | 0 | 0 |

- **paper:**
  - `paper/arxiv-2510.14528` (PaddleOCR-VL, seed)
  - `paper/arxiv-2603.10910` (GLM-OCR, seed)
  - `paper/arxiv-2509.22186` (MinerU2.5)
  - `paper/arxiv-2512.02498` (dots.ocr)
  - `paper/arxiv-2601.21957` (PaddleOCR-VL-1.5; new in L-000348)
  - `paper/arxiv-2507.05595` (PaddleOCR 3.0)
  - `paper/arxiv-2412.07626` (OmniDocBench; shared with B1 and B4; verified)
  - `paper/arxiv-2502.13923` (Qwen2.5-VL; new in L-000204)
  - `paper/arxiv-2504.10479` (InternVL3; new in L-000203)
  - `paper/arxiv-2410.21169` (survey; shared with B0, B1, B2 and B5)
- **dataset:**
  - `dataset/real5-omnidocbench` (verified in L-000414; shared with B8)
  - `dataset/xdocparse` (announced, not released; verified in L-000455)
- **method:**
  - `method/paddleocr-vl` (verified)
  - `method/mineru2-5` (verified)
  - `method/dots-ocr` (verified)
  - `method/glm-ocr` (verified in L-000414)
  - `method/pp-doclayoutv2` (verified in L-000414)
  - `method/paddleocr-vl-1-5` (verified in L-000414)
  - `method/pp-doclayoutv3` (verified in L-000414)
  - `method/qwen2-5-vl-7b-instruct` (grounding-prompt VLM of E-B6-02; checked in L-000455, fixed, still found)
  - `method/internvl3-8b` (grounding-prompt VLM of E-B6-02; checked in L-000455, fixed, still found)
- **concept:** `concept/document-parsing` (checked in L-000455, fixed, still found)
- **metric:**
  - `metric/omnidocbench-overall` (verified)
  - `metric/pageiou` (verified)
  - `metric/reading-order-edit-distance` (verified)
  - `metric/teds-s` (verified)
  - `metric/teds` (verified in L-000413)
  - `metric/dots-ocr-layout-f1` (checked in L-000455, fixed, still found)
- **code:** none yet.
  - Five `check_code` leads are open: L-000349 to L-000352 (from L-000211) and L-000364.
  - Two more were accepted in L-000455: `code/qwenlm-qwen3-vl` and `code/opengvlab-internvl`.
- **Ids linked from B6 cards but with no card** (number of linking cards in brackets):
  - OmniDocBench dataset slugs: `dataset/omnidocbench` (14), `dataset/omnidocbench-v1-5` (11), `dataset/omnidocbench-v1-0` (6)
  - metrics: `metric/omnidocbench-overall-edit` (5), `metric/layout-f1-iou-50-95` (3)
  - other datasets: `dataset/dots-ocr-bench` (4), `dataset/olmocr-bench` (3)
  - methods: `method/pp-structurev3` (3), `method/rt-detr`, `method/relation-detr`
  - general VLMs with rows but no card: `method/qwen2-5-vl-72b` (7 rows), `method/qwen2-5-vl-3b` (2), `method/qwen2-vl-72b` (6; `read_paper` accepted in L-000455)
  - papers: `paper/arxiv-2603.04205` (Real5-OmniDocBench paper; lead L-000403 queued)
  - code: six `code/` ids, including `code/opengvlab-internvl` and `code/qwenlm-qwen3-vl`
  - plus more ids linked once or twice.

## Coverage (datasets × methods)

Counts of rows in `results/results.csv` on 2026-12-19, after the L-000455 merge (up to r-1958). A row counts here if its dataset is an OmniDocBench version, Real5-OmniDocBench, XDocParse or dots.ocr-bench, or if its method is one of the B6 parsers or grounding-prompt VLMs.

| Dataset | Methods | Reported rows | Reproduced rows |
| --- | ---: | ---: | ---: |
| dataset/omnidocbench-v1-5 | 51 | 169 | 29 |
| dataset/omnidocbench-v1-0 | 9 | 53 | 0 |
| dataset/omnidocbench (version not given) | 6 | 20 (6 added in L-000455: r-1953 to r-1958, Qwen2.5-VL 3B/7B/72B) | 0 |
| dataset/real5-omnidocbench | 2 | 22 (r-1907 to r-1928) | 0 |
| dataset/xdocparse | 1 | 3 | 0 |
| dataset/dots-ocr-bench | 1 | 2 | 0 |
| dataset/d4la (MinerU2.5, PageIoU) | 1 | 3 | 0 |
| dataset/doclaynet (MinerU2.5 PageIoU; PaddleOCR-VL-1.5 layout stage, E-B6-01 add-on) | 2 | 3 | 3 (r-1929 to r-1931) |
| dataset/textbite, dataset/horae-lsv2, dataset/ocr-d-layout-gt-dta (B7/B4 runs with B6 parsers) | 2, 2, 1 | 0 | 8, 4, 2 |

B6 parsers on OmniDocBench v1.5. "Reproduced" is our layout-only COCO evaluation on all 1,355 pages (E-B6-01). "Reported" is the end-to-end Overall, which is a different metric, so the two columns cannot be compared:

| Method | Reported rows | Reproduced rows | Reproduced mAP / AP50 (pct) | Reported Overall (pct) |
| --- | ---: | ---: | --- | --- |
| method/paddleocr-vl | 7 | 2 | 49.86 / 62.84 (r-0393, r-0394) | 92.86 (r-0001, r-0901, r-1587) |
| method/paddleocr-vl-1-5 | 9 | 2 | 51.54 / 64.92 (r-1387, r-1388) | 94.50 (r-0905, r-1584, r-1903) |
| method/glm-ocr | 10 | 2 | 51.2 / 64.36 (r-0395, r-0396) | 94.62 (r-0067, r-0909); 94.35 (r-1585) |
| method/mineru2-5 | 5 (+5 under `dataset/omnidocbench`) | 2 | 37.71 / 48.81 (r-0397, r-0398) | 90.67 (r-0008, r-0897); 90.93 (r-1590) |
| method/dots-ocr | 5 (+7 under `dataset/omnidocbench`) | 2 | 38.87 / 49.52 (r-0399, r-0400) | 88.41 (r-0857, r-1598) |
| method/qwen2-5-vl-7b-instruct (grounding prompt, E-B6-02) | 2 (OmniDocBench edit en/zh, version unstated: r-1953, r-1954) | 2 | 3.51 / 5.35 on a 400-page subset (r-0775, r-0776) | n/a |
| method/internvl3-8b (grounding prompt, E-B6-02) | 0 | 2 | 0.25 / 0.77 on a 400-page subset (r-0777, r-0778) | n/a |

- No reproduced row tests a reported number. None of the papers reports a layout mAP for its parser, so every reproduced row is a new measurement, not a reproduction.
- PaddleOCR-VL-1.5 layout stage (PP-DocLayoutV3) on DocLayNet test, zero-shot, our own label map: 33.78 mAP / 53.53 AP50 mapped, 57.59 class-agnostic mAP (r-1929 to r-1931). DocLayout-YOLO and Docling Heron, trained on DocLayNet, reach 76.28 (r-0191) and 68.90 (r-0189); the gap is mostly label-set mismatch plus training data, not comparable as a ranking.
- The reading-order baselines (xy-cut, top-to-bottom, column-aware: r-0553 to r-0561) belong to B4.

## Leads

- Seeds (HANDOVER section 12): PaddleOCR-VL (L-000012) and GLM-OCR (L-000019) are done.
- The other B6 `read_paper` leads that are done: L-000013 (MinerU2.5) and L-000018 (dots.ocr).
- L-000414 ranked the 2 B6 inbox proposals from L-000348: both accepted (`chase_refs` on PaddleOCR-VL-1.5 at priority 2; `read_paper` HunyuanOCR, arXiv 2511.19575, at priority 3). Details in `leads/curated/L-000414.jsonl`.
- L-000455 ranked the 4 B6 inbox proposals from L-000203 and L-000204. Details are in `leads/curated/L-000455.jsonl`.
  - Accepted 3, all at priority 3: `read_paper` Qwen2-VL (arXiv 2409.12191); `check_code` `code/qwenlm-qwen3-vl`; `check_code` `code/opengvlab-internvl`.
  - The two `check_code` leads must not start a GPU run. They reuse the probe-set run `runs/20261217-experimenter-vlm-grounding-probe`, or they block.
  - Dead 1: `read_paper` InternVL2.5 (arXiv 2412.05271). It is a general-VLM report with no expected layout content, and no card or row uses it.
- Queue on 2026-12-19, before L-000455 is applied: 22 B6 leads open (L-000349 to L-000368, L-000447, L-000448) and 1 assigned (this curate lead).
- L-000211 ranked the 24 B6 inbox proposals:
  - accepted 21: 1 at priority 1, 15 at priority 2, 5 at priority 3;
  - marked 3 dead: two duplicates of the PaddleOCR-VL-1.5 backlog lead, and the out-of-scope CDM paper.
  - Details are in `leads/curated/L-000211.jsonl` and `logs/curator/L-000211.md`.
- Legacy: no B6 leads are staged in `legacy/leads/`, and no B6 rows exist in `legacy/mapping.csv`.

## Legacy accuracy (HANDOVER section 14.4)

| Leads with hints finished | Claims checked | agree | disagree | not in source | unreachable |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 | 0 |

- No B6 lead has carried `params.legacy`, and `legacy/seed_hints.json` has no entry for the B6 seeds.
- `hold` rows for B6 in `legacy/mapping.csv`: none (checked again in L-000455: 0 rows have block B6).
- L-000203 and L-000204 carried no `params.legacy`, so the tally is unchanged.

## Open questions

Disagreements over 1 point between sources (flagged by the curator in L-000211). Each pair has the same method, dataset and metric (`metric/omnidocbench-overall`, OmniDocBench v1.5). The README is the OmniDocBench repo README at commit 59b103c4; the survey is `paper/arxiv-2410.21169` v5, Table 2, p. 23.
1. **Mistral OCR:** README 78.83 (r-1607) vs survey 74.82 (r-0833).
   - In the survey PDF, the Mistral OCR row is identical in every column to the OCRFlux-3B row (74.82, 0.193, 68.03, 75.75, 80.23, 0.202). I checked this in the pdftotext output of the PDF (Table 2, p. 23, text lines 1123-1124).
   - This is most likely a copy error in the survey. r-0833 transcribes the paper correctly and stays as it is.
2. **DeepSeek-OCR 2:** README 89.17 (r-1594) vs survey 91.09 (r-0865). Not explained. The survey may have taken the number from the DeepSeek-OCR 2 report instead.
3. **Dolphin-1.5:** README 85.07 (r-1604) vs survey 83.21 (r-0881). Not explained.
4. Smaller differences, ≤ 1 point, not flagged:
   - GLM-OCR: 94.35 vs 94.62
   - MinerU2.5: 90.93 vs 90.67
   - FireRed-OCR: 92.07 vs 92.94
   - DeepSeek-OCR: 87.01 vs 87.36
   - Gemini-3 Pro: 90.17 vs 90.33
   - GPT-5.2: 85.75 vs 85.50

   These suggest the README leaderboard was re-run after the papers were written; `metric/omnidocbench-overall` records it as an open question.

Data model:

5. **There is no OmniDocBench dataset card.** Three slugs are used by cards and rows: `dataset/omnidocbench` (12 B6 rows, version not stated by dots.ocr; MinerU2.5's 1,355 pages match v1.5), `dataset/omnidocbench-v1-5` and `dataset/omnidocbench-v1-0`.
   - A dataset agent or scout needs to card v1.0, v1.5 and v1.6/v1.7 (README main branch) and link them.
   - The owner or curator then decides whether the 12 `dataset/omnidocbench` rows stay as they are (rows are never overwritten) or get a note.
6. **`metric/omnidocbench-overall-edit` and `metric/layout-f1-iou-50-95`** are used by rows and cards but have no card.

Open questions taken from the cards:

7. None of the four parser papers scores its layout stage alone with mAP. The only layout numbers are PageIoU (MinerU2.5) and the confidence-free F1 (dots.ocr). Both are defined only partly; see `metric/pageiou` and `metric/dots-ocr-layout-f1`.
8. PP-DocLayoutV2 is not described in the paper:
   - detector backbone, class list and training set are not stated (`method/pp-doclayoutv2`, `paper/arxiv-2510.14528`);
   - the "pointer network" citation points to the Relation-DETR paper.
9. GLM-OCR:
   - Figure 1 and Table 4 disagree: Table TEDS 93.5 vs 93.96, formula 94.3 vs 93.90;
   - whether the v1.5 numbers used the SDK defaults is not stated (`paper/arxiv-2603.10910`).
10. dots.ocr:
    - Table 3 "Unified" and Table 4 "U → U" differ for what should be the same model;
    - tables are LaTeX in the paper but HTML in the released prompt;
    - XDocParse and dots.ocr-bench (1,493 images, 100 languages) may be the same benchmark (`paper/arxiv-2512.02498`).
11. MinerU2.5:
    - P/R/F1@PageIoU is never defined, and F1 is above both P and R in some cells;
    - the label mapping to 5 broad categories is not given (`paper/arxiv-2509.22186`).
12. XDocParse is "will release" with no public copy (`dataset/xdocparse`). Its download lead is accepted at priority 3 and is expected to block.
13. **PaddleOCR-VL-1.5 speed:** Table 6 (1.4335 pages/s, A100, FastDeploy) and Table A8 (2.0160 pages/s, A100, FastDeploy, 72 DPI) differ; the report does not explain why (`method/paddleocr-vl-1-5`).
14. **PP-DocLayoutV3** has no standalone layout score and no parameter count in its report; our r-1381 to r-1388 and r-1929 to r-1931 are the only layout numbers, and they are filed under `method/paddleocr-vl-1-5` (`method/pp-doclayoutv3`).
15. **Real5-OmniDocBench:** page count, licence and Hugging Face access terms are not checked. L-000403 (its own paper, arXiv 2603.04205) should cover them (`dataset/real5-omnidocbench`).
16. **Empty `card` column:** the reproduced PaddleOCR-VL-1.5 rows r-1381 to r-1388 and r-1929 to r-1931 have no `card` value, because `method/paddleocr-vl-1-5` did not exist when they were written. Rows are never overwritten; the method card points to them instead.
17. No disagreement over 1 point among the 29 rows merged in L-000414: the four OmniDocBench v1.5 rows from the PaddleOCR-VL-1.5 report (r-1903 to r-1906) equal the survey rows r-0905 to r-0908 and README row r-1584.

18. **Qwen2.5-VL Table 5 (r-1953 to r-1958):** the paper does not state which OmniDocBench version, which edit metric (overall or text), the prompt or the resolution. The column says "Qwen2.5-VL 7B", not "Instruct". The rows use `dataset/omnidocbench` with split `en` / `zh`. No existing row shares method, dataset, split and metric, so nothing is flagged.
19. **E-B6-02 exact values:** the run notes print mAP / AP50 rounded (Qwen 3.5 / 5.4, InternVL 0.2 / 0.8). The exact values (3.51 / 5.35 and 0.25 / 0.77) are in the run's `metrics.json`. L-000455 added it as a source on both method cards.
20. **InternVL3-8B weights licence:** the model card front matter says Apache-2.0 (`license_name: qwen`), and its License section says MIT. The owner decides which applies (`method/internvl3-8b`).
21. **`concept/document-parsing`:** two statements the survey does not make were removed in L-000455. Their wording is now an open question on the card.
22. **Duplicate check, L-000455:** no duplicates among the 28 B6 cards (slugs, titles and aliases compared). `paper/arxiv-2502.13923` and `method/qwen2-5-vl-7b-instruct` are separate card types by design.

## Budget used (defaults from HANDOVER section 9)

| Budget | Limit | Used |
| --- | --- | --- |
| Citation depth | hop ≤ 3 | max hop 2 (in queue and inbox) |
| Papers carded | ≤ 150 | 10 paper cards with B6 (2 of them shared seeds of B0/B1); 7 % |
| Downloads | ≤ 200 GB total, ≤ 50 GB per dataset | OmniDocBench 1.55 GB (measured, `resources/storage.csv`; shared with B1/B4). Parser and VLM weights are not measured. |
| GPU | ≤ 40 GPU-hours total, ≤ 6 hours per run | **about 39.3 GPU-h (about 98 %)**, from the run notes listed below |

GPU-hours from the run notes of E-B6-01 and E-B6-02:

| Run | GPU-h |
| --- | ---: |
| `20261128-experimenter-paddleocrvl-omnidocbench` | 13.5 process-h, plus about 5 wasted on an accidental re-run |
| `20261211-experimenter-dots-ocr-omnidocbench` | 7.86 |
| `20261217-experimenter-vlm-grounding-omnidocbench` | 5.6 + 2.6 |
| `20261217-experimenter-vlm-parsers-probe` | about 2 |
| `20261210-experimenter-mineru2-5-omnidocbench` | about 1.34 |
| `20261217-experimenter-vlm-grounding-probe` | 1.30 (3404 + 1267 GPU-s) |
| `20261210-experimenter-glm-ocr-omnidocbench` | 0.085 |
| `20261219-experimenter-paddleocr-vl-1-5-doclaynet-zeroshot` | 0.272 (scored run 0.096 plus the threshold diagnostic) |
| `20261219-experimenter-paddleocr-vl-1-5-omnidocbench-layout` | 0.047 |

- PaddleOCR-VL runs on TextBite, HORAE-LSv2 and OCR-D are counted under B7 (E-B7-03) and B4 (E-B4-03).
- **This is past the 80 % stop (32 GPU-h, rule 7.7).** No new B6 GPU run should start until the owner raises the budget or decides otherwise.
