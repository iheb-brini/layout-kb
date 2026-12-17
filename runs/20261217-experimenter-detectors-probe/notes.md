# E-B2-01: six published layout detectors on the 60-page probe set (2026-12-17)

Question (experiments.csv): does each released model run, and what does it output on the same 60 pages?
All six ran on all 60 pages (0 failures), on DGX A100 GPUs 2 and 3, from one shared venv
(torch 2.4.1+cu121; see env.txt). There is no ground truth, so there are no scores.
Pack: `experiments/E-B2-03/` (`run_probe.sh`, `predict.sh`, `probe_report.py`), which calls the E-B2-02 and E-B2-04 predictors unchanged.

Detectors (settings as released; config.yaml has the pins):
- `doclayout-yolo`: DocLayout-YOLO, released DocLayNet checkpoint, input 1120.
- `yolo-doclaynet`: hantian YOLO26-L, input 1024.
- `aryn-deformable-detr`: Aryn Deformable DETR, input 800/1333.
- `docling-heron`: Docling Heron, RT-DETRv2-based, input 640.
- `ours-doclayout-yolo-15ep` and `ours-rtdetrv2-r50-12ep`: our E-B2-04 fine-tunes on DocLayNet.

All of them predict the 11 DocLayNet classes. Heron's extra classes (Code, Form, Key-Value Region, Checkbox, Document Index) are dropped by `predict.py`, so some of Heron's form output is lost here.

## Numbers (table.md, summary.csv, per-page.csv)

| method | s/page (inference) | peak GPU MB | median boxes/page (score >= 0.3) | pages with <= 1 box |
|---|---|---|---|---|
| doclayout-yolo | 0.56 | 2,814 | 4.5 | 15 |
| yolo-doclaynet | 0.23 | 3,610 | 4 | 19 |
| aryn-deformable-detr | 0.49 | 24,706 | 4 | 12 |
| docling-heron | 0.30 | 2,554 | 28 | 2 |
| ours-doclayout-yolo-15ep | 0.30 | 918 | 3 | 22 |
| ours-rtdetrv2-r50-12ep | 0.13 | 6,868 | 13 | 5 |

Notes on the numbers:
- Timing is the predictor's own inference loop. It includes image decoding, and the first-image warm-up is spread over the 60 pages. Model load is excluded.
- The machine was heavily loaded (load average about 250 on 48 cores), so CPU-bound pre- and post-processing is slower than on an idle machine. Treat these as rough. E-B2-03 measures speed on 2,723 M6Doc pages.
- Aryn's 24.7 GB peak comes from batch 8 at 800–1333 px with Deformable DETR. With batch 1 it would need far less (not measured).

## What the outputs look like (examples/, 6 sheets; panels in the order of the table)

1. **Born-digital paper and report pages** (paper-*, report-*): all six give similar, plausible block layouts, with about 13–22 boxes per page.
   - Text, Section-header, Table, Picture and Caption sit where expected.
   - These pages are in-domain for DocLayNet (scientific articles, financial reports).
2. **Forms, drawings and manuscripts collapse to one box.** Five of the six detectors (all but Heron) label most form, drawing and handwritten pages as a single page-sized Picture (or Table on forms).
   - Pages where at least half the kept boxes are Picture or Table, out of the form, drawing and handwriting pages: doclayout-yolo 15, yolo-doclaynet 17, Aryn 22, Heron 9, ours-YOLO 21, ours-RT-DETRv2 11.
   - On the Qur'an folio (handwriting-03), every model except Heron draws one page-sized Picture. Heron finds three text lines and misses the rest.
   - On the SF-1449 form (form-05), the YOLO models and Aryn call the whole form a Picture or Table. Heron instead returns field-label-sized Text and Section-header boxes, about 74 boxes per form page. Its dropped Form and Key-Value classes would have covered the rest.
   - This matches E-B0-01, where XY-cut and whitespace also returned one region on many of these pages. The page types are simply outside DocLayNet.
3. **Old two-column print** (print-06, Gartenlaube 1885): every model finds the column text blocks.
   - The three YOLO-family models' panels show no Picture box on the large engraving at score >= 0.3. The two DETR-family models and Heron box it.
   - This is one page only; it would need GT to make a claim.
4. **Heron is the densest detector**, with a median of 28 boxes per page, against 3–13 for the others. Its boxes are smaller (lines and fields rather than blocks) and it almost never collapses to one box (2 pages).
   - It runs at 640x640 input, the lowest resolution of the six.
5. **Our fine-tunes behave like their release counterparts:**
   - ours-YOLO is close to the released DocLayout-YOLO;
   - ours-RT-DETRv2 is denser (13 boxes per page) and collapses less often than the YOLO family.
   - Both were trained on DocLayNet only, for 15 and 12 epochs (E-B2-04).

## Incident during the smoke test

The DocLayout-YOLO fork's `select_device` (older Ultralytics) overwrites `CUDA_VISIBLE_DEVICES` with its device string. So in the first smoke test, CUDA_VISIBLE_DEVICES=2 with device "0" sent two 3-page runs (about 30 s each, under 1 GB) to physical GPU 0, which another user's job was using.
- Fixed in `experiments/E-B2-03/common.sh`: the two DocLayout-YOLO methods now run with CUDA_VISIBLE_DEVICES unset and device = the physical index.
- Checked with nvidia-smi: memory rises only on GPU 2.
- All runs in this folder were made after the fix, and per-method `gpu_mem.txt` confirms the GPU used.

## Files
config.yaml, command.txt, env.txt, log.txt, metrics.json, table.md, summary.csv, per-page.csv, examples/ (credits in examples/README.md).
Raw predictions (COCO results JSON, all scores) are in `$DATA_ROOT/E-B2-03/preds/probe/`, and go into the E-B2-03 archive on Drive.
