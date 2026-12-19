# E-B6-01 add-on: DocLayout-YOLO (DocStructBench checkpoint) on OmniDocBench v1.5 layout

Approved by the user on 2026-12-19 as a short job on GPUs 4-5 (cap 3 GPU-h for three detectors). The released detector is run zero-shot on all 1,355 OmniDocBench v1.5 pages and scored exactly like the parser rows r-0393 (PaddleOCR-VL v1), r-0395 (GLM-OCR), r-0397, r-0399 and r-1387 (PaddleOCR-VL-1.5).

## What was run
- **Model.** `juliozhao/DocLayout-YOLO-DocStructBench@8c3299a3`, file `doclayout_yolo_docstructbench_imgsz1024.pt`, sha256 `9a2ee022…86e2` (= HF LFS oid). doclayout-yolo 0.0.4, torch 2.5.1 cu124, fp32.
  - Input imgsz 1024 (the file name and the checkpoint's `train_args.imgsz`). The 2024 paper says the longer side is 1280 when fine-tuning on DocStructBench (arXiv 2410.12628, Sec. 5.3); the released file is the 1024 one, so 1024 is used.
  - conf 0.001, NMS IoU 0.7, max 300 boxes, batch 8. This is the E-B2-02 DocLayout-YOLO setting (r-0191, r-0311), not conf 0.0. The toolkit keeps the 100 best-scored boxes per page in any case.
- **Predictor.** `experiments/E-B2-02/predict.py`, unchanged except the GPU fix below. The image list comes from `experiments/E-B6-01/detectors_odb.py images`; its categories are the model's own 10 class names, so predict.py's name check maps every class to itself and drops nothing.
- **Map.** The 10 DocStructBench classes are the 10 OmniDocBench layout eval classes. `plain text` becomes `text` and every other class keeps its name (`label_map.json`). Nothing is dropped, and no caption or footnote rule is needed.
- **Scorer.** The same as r-0393: `odb_layout_eval.py` with the pack's `layout_detection.yaml` (paths filled by sed, as run.sh does).
  - Toolkit: OmniDocBench v1_5 commit 59b103c4, `detection_eval`, mmeval 0.2.1 COCODetection bbox, classwise. mmeval's `proposal_nums` is (1, 10, 100), so AP is at maxDets 100.
  - GT `reference` blocks are left unmapped, as in the official config.
  - Detector scores are kept. The toolkit reads `score` with `if item.get('score')`, so a score of exactly 0 would become 1.0. No box has score 0 (minimum 0.001).
- **Data.** OmniDocBench v1.5 was restored from Drive `datasets/omnidocbench/omnidocbench.tar.zst` (member `omnidocbench/raw` only).
  - HF revision 91fe284b. `OmniDocBench.json` sha256 `90a4cf46…a51c` matches.
  - `setup.sh SKIP_PADDLE=1` re-verified all 1,357 files against the HF LFS sha256 and fetched nothing.

## Checks
- **Scorer chain.** The archived r-0393 prediction file, rescored in this freshly built toolkit env, gives 0.4985808143111989 / 0.6284217055676978, identical to r-0393/r-0394.
- **GPU placement and reproducibility.** The first full run went to physical GPU 0 by mistake (see "GPU incident"). The run was repeated on GPU 4.
  - The two prediction files have the same 106,990 boxes, the same scores (max difference 0.0), and 4 boxes whose coordinates differ in the first decimal.
  - The scores agree on every metric to the last digit. The GPU 4 run is the one reported.

## Result (toolkit fractions shown as %, all 1,355 pages, 0 failed)

| | coco-map | AP50 | AP75 | title | text | abandon | figure | figure_caption | table | table_caption | table_footnote | isolate_formula | formula_caption |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **DocLayout-YOLO DocStructBench (this run)** | **56.14** | **68.16** | 60.45 | 58.70 | 77.13 | 36.21 | 66.18 | 46.01 | 83.93 | 48.77 | 53.12 | 66.53 | 24.79 |
| PaddleOCR-VL-1.5 (r-1387) | 51.54 | 64.92 | 56.58 | 52.57 | 68.54 | 37.93 | 65.94 | 23.42 | 93.51 | 29.08 | 53.49 | 66.27 | 24.65 |
| PaddleOCR-VL v1 (r-0393) | 49.86 | 62.84 | 54.30 | 46.58 | 69.23 | 34.95 | 66.39 | 21.19 | 92.40 | 27.05 | 53.04 | 63.04 | 24.69 |

- **Overall.** +4.6 mAP over PaddleOCR-VL-1.5 and +6.3 over v1.
  - The gain is in text (+8.6 over 1.5), title (+6.1), and above all the two caption classes (figure_caption +22.6, table_caption +19.7). DocStructBench has native figure/table caption classes, while the PaddleOCR-VL rows depend on our proximity split.
  - Table is lower (83.9 vs 93.5) and abandon slightly lower.
- **Box sizes.** AP_s 23.80, AP_m 29.59, AP_l 60.15 (v1: 29.64 / 26.06 / 54.50).
- **By data source** (mAP; v1 r-0393 in brackets):
  - PPT2PDF 53.36 (49.91), academic_literature 75.65 (62.52), book 56.06 (49.97), colorful_textbook 54.40 (44.61), exam_paper 54.95 (50.11), magazine 56.89 (55.94), newspaper 45.64 (41.71), research_report 81.08 (70.04).
  - **note 12.30 (37.47)**: handwritten notes collapse.
  - Mean over the 9 sources: 54.48.
- **Boxes.** 106,990 raw boxes, all scored. Counts by class are in `conversion_stats.json`.

### Possible train/test overlap (flag, not proven)
- 170 of the 1,355 OmniDocBench v1.5 images are named `docstructbench_*`, which suggests these pages come from the DocStructBench pool this checkpoint was trained on.
  - The DocLayout-YOLO paper does not mention OmniDocBench or any overlap (arXiv 2410.12628, Sec. 5.1 and App. A.1, read 2026-12-19).
  - Its split sizes are also inconsistent: 7,310/2,645 in Sec. 5.1 against 9,082/2,232 in App. A.1.
- Diagnostic (`subset_docstructbench_named.json`): the pages were cut by name and each part scored alone with the same config.

| mAP | 170 `docstructbench_*` pages | other 1,185 pages |
| --- | --- | --- |
| DocLayout-YOLO DocStructBench | 70.40 | 53.83 |
| PaddleOCR-VL v1 (r-0393 predictions) | 60.95 | 48.46 |
| docling-heron | 42.58 | 36.58 |
| DocLayout-YOLO DocLayNet | 39.28 | 29.52 |

- Every model scores higher on the `docstructbench_*` pages, so they are easier.
  - The DocStructBench checkpoint's lead over v1 is +9.4 there and +5.4 on the rest.
  - Without those pages it still leads v1 by 5.4 mAP.
- Whether any of the 170 pages are in the DocStructBench train split cannot be checked: DocStructBench is not public.
- Any result row should carry this flag.

### Reported number
- results.csv and cards/ hold no DocLayout-YOLO OmniDocBench layout number, and the OmniDocBench paper (arXiv 2412.07626) is not carded (lead L-000011 is open).
- The paper's HTML v2 (read 2026-12-19) has Table 6, "Component-level layout detection evaluation on OmniDocBench layout subset: mAP results by PDF page type".
  - DocLayout-YOLO (v10m) gets an **average of 47.38**. By page type: Book 43.71, Slides 48.71, Research Report 72.83, Textbook 42.67, Exam Paper 35.40, Magazine 51.44, Academic Lit. 64.64, Notes 9.54, Newspaper 57.54.
  - The checkpoint is not named. The benchmark is OmniDocBench v1.0 (981 pages). The mAP definition, class set and threshold are not given.
  - Our closest analogue is the mean over the 9 v1.5 data sources, 54.48. The two are **not comparable**: different version, page set, and probably class set and scorer.
  - The pattern agrees: Notes is by far the worst (9.54 there, 12.30 here) and research reports are the best.
  - Not proposed as a reproduction of the paper's number.

## Cost
- **Scored run.** 144 s wall = **0.040 GPU-h**, one process on physical GPU 4. Model load included. 1,355/1,355 pages ok.
  - 0.105 s/page in the predict loop (0.106 s/page wall).
  - Peak GPU memory sampled: 2,463 MiB.
- **All GPU work of the three detector runs:** 829 GPU-s = **0.230 GPU-h** of the 3 GPU-h cap, including smoke tests and the repeated YOLO runs. Of these, 355 s ran on physical GPU 0 by mistake.
  - Wall clock 15:34:34-15:48:45 CET, 2026-12-19.

## GPU incident (rule breach, reported)
- `predict.py`'s YOLO path calls Ultralytics `select_device('cuda:0')`, which sets `CUDA_VISIBLE_DEVICES='0'` before CUDA starts.
  - Our `CUDA_VISIBLE_DEVICES=4` (and 5) was therefore overridden, and the first smoke test (10 s) and both first full YOLO runs (175 s and 170 s, 15:34:34-15:37:45) ran on **physical GPU 0**, where another agent's PaddleOCR-VL process was running.
  - It was found from the GPU 4/5 memory samples, which stayed at 1 MiB.
- That agent's GPU 0 process (PID 3564704 at 15:25) had been replaced by PID 3652416 at 15:42:33. Its processes on other GPUs were also cycling (GPU 3 restarted at 15:35:25), so a crash cannot be confirmed or excluded from here.
- **Fix:** `predict.py` now calls `torch.cuda.init()` before `model.predict`, so the later rewrite of the variable has no effect.
  - Verified: the process appeared on bus 93:00 (GPU 4) and 99:00 (GPU 5), and the log prints the device.
  - Both YOLO runs were repeated on GPUs 4 and 5. The heron path (transformers) was never affected: its memory showed on GPU 4.
  - Earlier E-B2-02-style YOLO runs launched with `CUDA_VISIBLE_DEVICES=N --device cuda:0` probably also ran on physical GPU 0.

## Code changes (uncommitted)
- `experiments/E-B6-01/detectors_odb.py` (new):
  - The `images` subcommand writes the image list for predict.py.
  - The `convert` subcommand turns predict.py's COCO results into the toolkit's page format, holds the two label maps, and offers `--caption proximity|figure`.
- `experiments/E-B2-02/predict.py`: `torch.cuda.init()` on the YOLO path when the device is cuda (see above). Boxes and scores are unchanged.

## Files
- Predictions: `$DATA_ROOT/_preds/E-B6-01-detectors-odb/doclayout-yolo-docstructbench/` (pred.json, layout_omnidocbench.json, images.json, logs, GPU samples).
  - The GPU 0 copy is in `..._ran-on-gpu0/`.
- Work: `$DATA_ROOT/_work/E-B6-01-detectors-odb/` (scores, subset scores, scripts, logs, the Drive tarball).
- Weights: `$DATA_ROOT/_weights/doclayout-yolo-docstructbench/`.
- Method card: `cards/methods/doclayout-yolo.md` exists. It has no DocStructBench-checkpoint section.

## Archive

Predictions, toolkit scores, subset scores and logs: Drive `experiments/E-B6-01/E-B6-01-detectors-odb-outputs.tar.zst` (md5 aaa0382045160cb418d919f484dbbd26, 140 files). Local copies deleted 2026-12-19. Result rows r-1625 to r-1630.
