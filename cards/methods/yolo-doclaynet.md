---
id: method/yolo-doclaynet
type: method
title: "YOLO DocLayNet (hantian / FreeOCR-AI release)"
aliases: ["yolo-doclaynet", "hantian/yolo-doclaynet", "FreeOCR-AI/yolo-doclaynet", "ppaanngggg/yolo-doclaynet", "YOLO26-L DocLayNet", "yolo26l-doclaynet", "YOLOv8-DocLayNet"]
blocks: [B2]
status: verified
scope: in
sources:
  - url: https://huggingface.co/hantian/yolo-doclaynet/blob/49b97586dbd3bdae169e8f5e165710d0facf5f1e/README.md
    where: "s1: Hugging Face model card README at revision 49b97586dbd3bdae169e8f5e165710d0facf5f1e (read in full 2026-12-19; byte-identical to main): YAML header lines 1-10 (license agpl-3.0, datasets ds4sd/DocLayNet); line 12 (link to GitHub); 'Introduction' lines 14-19; 'Method' lines 25-31; 'Usage' lines 33-41; 'Dataset' lines 43-64"
  - url: https://huggingface.co/api/models/hantian/yolo-doclaynet/tree/49b97586dbd3bdae169e8f5e165710d0facf5f1e
    where: "s2: Hub model API (https://huggingface.co/api/models/hantian/yolo-doclaynet) and tree API at the revision, read 2026-12-19: sha 49b97586..., createdAt 2024-05-15T09:39:44Z, lastModified 2026-02-28T14:32:21Z, 22 .pt files (yolo26 n/s/m/l, yolov10 n/s/m/b/l, yolov11 n/s/m/l, yolov12 n/s/m/l, yolov8 n/s/m/l/x; count corrected from 23 by curator L-000457, tree API re-read 2026-12-19); yolo26l-doclaynet.pt 53,098,213 bytes, LFS sha256 073e36227b23d9125636a68babbdf5ae0326581f5464cdbb160c0a15cc2ce95b"
  - url: https://huggingface.co/api/models/hantian/yolo-doclaynet/commits/main
    where: "s3: commit list read 2026-12-19: 28 commits; first 'initial commit' 2024-05-15; 'Upload yolov8n-doclaynet.pt' 2024-05-16; yolov9m/s/t deleted 2026-02-28 13:30-13:31; yolo26l-doclaynet.pt uploaded 13:35, deleted 14:32:00 and re-uploaded 14:32:21 on 2026-02-28 (head 49b97586dbd3)"
  - url: https://github.com/FreeOCR-AI/yolo-doclaynet/blob/61de66bdb4ce60382e72c8e29c1cb33ed7a7306b/README.md
    where: "s4: GitHub README at commit 61de66bdb4ce (read in full 2026-12-19): 'Latest Updates' lines 9-15; 'Detailed Model Performance Metrics (Parameters/mAP50-95)' table lines 36-44; 'Why this repo?' lines 48-54; 'What I did?' lines 56-62; 'How to use?' lines 64-79; 'Prepare data' lines 104-122; 'Train & Eval' lines 124-141; 'Detail Results' tables lines 143-251 (YOLOv26 table lines 145-161)"
  - url: https://github.com/FreeOCR-AI/yolo-doclaynet/blob/61de66bdb4ce60382e72c8e29c1cb33ed7a7306b/convert_dataset.py
    where: "s5: convert_dataset.py whole file (64 lines): class names lines 18-30; bbox division by 1025 lines 51-55; category_id - 1 line 58"
  - url: https://github.com/FreeOCR-AI/yolo-doclaynet/blob/61de66bdb4ce60382e72c8e29c1cb33ed7a7306b/train.py
    where: "s6: train.py whole file (defaults lines 6-12: epochs 40, imgsz 1024, batch 8, seed 42, mosaic 1.0; model.train lines 25-34) and eval.py whole file (model.val on split test, batch 8, lines 5-12) at the same commit"
  - url: https://api.github.com/repos/FreeOCR-AI/yolo-doclaynet
    where: "s7: GitHub API read 2026-12-19 (the old path ppaanngggg/yolo-doclaynet returns 301 to repository id 800009983): full_name FreeOCR-AI/yolo-doclaynet, license AGPL-3.0, created 2024-05-13T14:27:11Z, pushed 2026-03-10T04:55:11Z, 165 stars, language Python; commits API: 49 commits, head 61de66bdb4ce 2026-03-10 'update yolov26x model'"
  - url: results/results.csv
    where: "s8: rows with method = method/yolo-doclaynet, read 2026-12-19: 23 rows; 7 reproduced (r-0199, r-0200, r-0602, r-0603, r-0614, r-0615, r-0625) and 16 reported from the README (r-1959..r-1974, merged by curator L-000457)"
  - url: runs/20261201-experimenter-yolo-doclaynet-doclaynet/notes.md
    where: "s9: sections 'Known differences', 'Result vs reported' (PROVISIONAL paragraph with per-class AP and AP75) and 'Surprises / problems' (predict.py 165.9 s for 4,999 images, 0.0332 s/img; 3,605 MiB one mid-run sample; DocLayNet test 4,999 images / 66,531 boxes); config.yaml lines 12-13 (batch 8, precision fp32) and env.txt line 69 (NVIDIA A100-SXM4-40GB) in the same run folder"
  - url: runs/20261217-experimenter-detectors-same-protocol/notes.md
    where: "s10: 'Answer' paragraph, results table row 'yolo-doclaynet (YOLO26-L)', item 5 'Speed and memory' table (YOLO26-L 0.154 s/page, 3,610 MB peak, M6Doc 2,723 pages, one image at a time, machine load average about 250)"
  - url: leads/queue.jsonl
    where: "s11: lead L-000395 (read_paper paper/arxiv-2509.25164, 'YOLO26: Key Architectural Enhancements and Performance Benchmarking for Real-Time Object Detection'), read 2026-12-19"
links: [dataset/doclaynet, dataset/canonical-doclaynet, dataset/m6doc, dataset/d4la, metric/coco-map, metric/coco-ap50, metric/coco-map-class-agnostic, method/doclayout-yolo, method/aryn-deformable-detr, method/docling-heron, method/rtdetrv2, paper/arxiv-2206.01062, paper/arxiv-2509.25164]
created_by: scout
updated: 2026-12-19
dead_reason: null
---

## What it is (≤5 lines)
- A family of Ultralytics YOLO detectors (YOLOv8, v9, v10, v11, v12, YOLO26) fine-tuned on DocLayNet by one author and released as `hantian/yolo-doclaynet` on Hugging Face, licence agpl-3.0 in the card header; the YOLOv9 files were later deleted. [s1] [s2] [s3]
- The code is the GitHub repository FreeOCR-AI/yolo-doclaynet (formerly ppaanngggg/yolo-doclaynet), AGPL-3.0, created 2024-05-13. [s1] [s7]
- The author states the work as: a script converting DocLayNet to YOLO format, code for training, testing and serving, and trained YOLO models "in all sizes and versions". [s4]
- No paper or technical report exists; the README and model card are the only defining sources, and they cite only Ultralytics and the DocLayNet repository. [s1] [s4]
- In this knowledge base `method/yolo-doclaynet` means the YOLO26-L checkpoint `yolo26l-doclaynet.pt` at revision 49b97586, the only one we ran. [s8] [s9]

## Paradigm
- detection (single-stage CNN detector, Ultralytics YOLO; architecture taken unchanged from Ultralytics base models). [s4] [s6]

## Inputs / outputs
- Input: a page image; training and the defaults of `train.py` use image size 1024. [s6]
- Output: Ultralytics detection results (class-labelled axis-aligned boxes with scores), loaded with `ultralytics.YOLO(<model file>)`. [s1] [s4]
- Classes: the 11 DocLayNet labels, indices 0-10 = Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text, Title (DocLayNet COCO `category_id` minus 1). [s5]
- `main.py` serves the model over HTTP (README: "python main.py", API docs at localhost:8000/redoc). [s4]

## Key idea (≤5 lines)
- No new architecture: pick an Ultralytics base model and fine-tune it on DocLayNet with the stock Ultralytics trainer. [s4] [s6]
- Data: DocLayNet_core.zip v1.0 COCO files converted to YOLO txt labels; every box coordinate is divided by 1025 (a fixed page size, not the per-image width/height). [s4] [s5]
- `train.py` defaults: 40 epochs, imgsz 1024, batch 8, seed 42, mosaic 1.0; the README does not say which settings produced each released checkpoint. [s4] [s6]
- Evaluation: `eval.py` runs Ultralytics `model.val` on the test split (batch 8), i.e. the Ultralytics validator, not pycocotools. [s4] [s6]
- A preprocessed copy of the YOLO-format data is published as Hugging Face dataset `hantian/doclaynet-for-yolo`. [s4]

## Reported results
- README table "Parameters/mAP50-95", described as the DocLayNet test set; YOLO26 column: n 2.4M/0.774, s 9.5M/0.803, m 20.4M/0.81, l 24.8M/0.82, x 55.7M/0.819. [s4]
- Other columns (Large size): YOLOv12 0.792, YOLOv11 0.793, YOLOv10 0.790, YOLOv9 0.782, YOLOv8 0.783. [s4]
- Per-class YOLO26-L (test, mAP50-95): Caption 0.77, Footnote 0.823, Formula 0.816, List-item 0.879, Page-footer 0.699, Page-header 0.786, Picture 0.811, Section-header 0.761, Table 0.893, Text 0.908, Title 0.878; "All" row 66,454 boxes. [s4]
- YOLO26 n/s/m/l/x overall and YOLO26-L per-class values are rows r-1959..r-1974 of results/results.csv (16 rows, kind reported, unit fraction; overall YOLO26-L 0.82 is r-1962). [s4] [s8]
- Reproduced (ours), YOLO26-L at revision 49b97586, longest side 1024 letterbox, conf 0.001, NMS IoU 0.7, max 300 boxes, pycocotools COCOeval bbox: [s8] [s9]
  - DocLayNet test (4,999 images): COCO mAP 77.31 pct (r-0199), AP50 88.36 pct (r-0200), class-agnostic mAP 84.95 pct (r-0625). [s8] [s9]
  - Zero-shot M6Doc test, mapped to DocLayNet classes: mAP 21.46 pct (r-0602); class-agnostic 43.42 pct (r-0603). [s8] [s10]
  - Zero-shot D4LA test, mapped: mAP 14.05 pct (r-0614); class-agnostic 44.87 pct (r-0615). [s8] [s10]
- Our test mAP 77.31 is 4.69 points below the README's 0.82; the README's stated eval path is `eval.py` (Ultralytics validator) on the author's /1025 YOLO conversion, so the two are not like for like and no reproduced verdict is set. [s5] [s6] [s9]
- The README's test "All" row counts 66,454 boxes; the official DocLayNet COCO test file we scored has 66,531 boxes. [s4] [s9]

## Code / weights
- Weights: https://huggingface.co/hantian/yolo-doclaynet; `yolo26l-doclaynet.pt` 53,098,213 bytes, LFS sha256 073e36227b23d9125636a68babbdf5ae0326581f5464cdbb160c0a15cc2ce95b, licence agpl-3.0. [s1] [s2]
- The YOLOv9 weights were deleted from the Hub on 2026-02-28, although the README still lists YOLOv9 results. [s3] [s4]
- The "x" (extra-large) checkpoints of YOLOv10, v11, v12 and YOLO26 are not on the Hub; the README links them to paid buymeacoffee.com pages. [s2] [s4]
- `yolo26l-doclaynet.pt` was uploaded, deleted and re-uploaded on 2026-02-28; our runs used the last upload (revision 49b97586). [s3] [s8]
- Code: https://github.com/FreeOCR-AI/yolo-doclaynet (AGPL-3.0, 49 commits, last push 2026-03-10); no `code/` card yet; the `check_code` proposal L-000191-1 was accepted at priority 3 by curator L-000457. [s7]
- Our runs used predictor `experiments/E-B2-02/predict.py` and scorer `experiments/E-B2-02/eval_coco.py`. [s8] [s9]

## Compute
- Params per README: YOLO26-L 24.8 M; YOLO26-N 2.4 M; YOLO26-X 55.7 M. GPU memory and speed are not stated by the author. [s4]
- Ours, DocLayNet test, one A100, fp32, batch 8: 165.9 s for 4,999 images (0.0332 s/img); one mid-run memory sample 3,605 MiB (peak not sampled). [s9]
- Ours, M6Doc test, one image at a time on a heavily loaded machine: 0.154 s/page, peak 3,610 MB. [s10]

## Open questions
- Training settings (epochs, image size, initial weights, train/val split) of the released YOLO26-L checkpoint are not published. [s4] [s6]
- YOLO26 architecture has no Ultralytics paper in the sources read; a third-party YOLO26 paper is queued as L-000395. [s11]
