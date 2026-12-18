# E-B6-02 — grounding prompts on general open-weight VLMs

Row `E-B6-02` in `resources/experiments.csv` (approved 2026-12-17, batch 2). Zero-shot inference only.

## Question

Can a general open-weight VLM, asked once per page with a grounding prompt, return layout boxes that are usable
next to dedicated layout models and document parsers? We measure:
- on the 60-page probe set (no GT): parse rate, boxes per page and time;
- on OmniDocBench v1.5: COCO layout mAP with the official toolkit, on the same footing as the E-B6-01 parsers.

## Models (owner may change this choice)

The owner did not pick models. The default, set in the experiment row, is one Qwen and one InternVL model of
about 8B parameters, each in bf16 on one A100 40 GB:

| Model | Weights (pinned) | Licence | Loading |
| --- | --- | --- | --- |
| Qwen2.5-VL-7B-Instruct | `Qwen/Qwen2.5-VL-7B-Instruct@cc594898137f460bfe9f0759e9844b3ce807cfb5` | Apache-2.0 (HF `cardData.license`) | `Qwen2_5_VLForConditionalGeneration`, `AutoProcessor`, `qwen_vl_utils.process_vision_info` (model card, "Using 🤗 Transformers to Chat"); attention `sdpa` (flash-attn not installed) |
| InternVL3-8B | `OpenGVLab/InternVL3-8B@853e3a797a661694b1b8ece0cb72dc2b23e3dac9` | MIT (card "License"; HF tag apache-2.0; Qwen2.5 LM part under Apache-2.0) | `AutoModel(trust_remote_code=True)`, card's `load_image` (448 px tiles, `max_num=12`, thumbnail), `model.chat` / `model.batch_chat`; `use_flash_attn=False` |

**The owner can change this choice.** Newer open releases of the same size that would fit one A100 40 GB in
bf16 (not run here):
- `Qwen/Qwen3-VL-8B-Instruct` (rev `0c351dd0…`, created 2025-10-11, Apache-2.0). Note: Qwen3-VL grounding uses
  coordinates relative to 0–1000, not absolute pixels, so the parser needs the InternVL-style rescaling.
- `OpenGVLab/InternVL3_5-8B` (rev `9bb6a56a…`, created 2025-08-25, Apache-2.0).

## Grounding output formats (as documented)

- **Qwen2.5-VL:** a JSON list `[{"bbox_2d": [x1, y1, x2, y2], "label": "..."}]`, usually inside a ```` ```json ```` fence,
  in **absolute pixels of the resized model input** (`image_grid_thw[1:] * 14`). Source: Qwen2.5-VL
  spatial-understanding cookbook, `cookbooks/spatial_understanding.ipynb` at `QwenLM/Qwen3-VL@f61c3cdc` (the
  Qwen2.5-VL version of the notebook; the repo was renamed). There: system prompt `"You are a helpful assistant"`,
  user content = text then image, prompt "Outline the position of each small cake and output all the coordinates in
  JSON format.", and the plotting helper rescales by `input_width/height = image_grid_thw * 14`. The cookbook's API
  example uses `min_pixels = 512*28*28`, `max_pixels = 2048*28*28`; we use the same range (the model's own default
  allows up to 16384*28*28).
- **InternVL3:** `<ref>label</ref><box>[[x1, y1, x2, y2], ...]</box>`, coordinates normalised to **0–1000** of the
  image width and height. Source: InternVL docs, "Chat data format", grounding / detection section
  (https://internvl.readthedocs.io/en/latest/get_started/chat_data_format.html: "we normalize each coordinate box to
  the range [0, 1000]"; the V3Det example question "Please detect and label all objects in the following image and
  mark their positions." and answers like `<ref>bomb</ref><box>[[473, 61, 552, 181], [569, 61, 648, 183]]</box>`), and
  `internvl_chat/eval/refcoco/evaluate_grounding.py` at `OpenGVLab/InternVL@2410d1db` (divides by 1000, multiplies by
  width/height). The InternVL3-8B model card itself documents only general chat; we keep its default system message
  (template `internvl2_5`).

## Prompt (fixed before any run; `prompts.py`, id `e-b6-02-v1`)

One prompt per page. The label list is the ten OmniDocBench v1.5 layout-evaluation classes
(toolkit v1_5 `configs/layout_detection.yaml`, `eval_cat.block_level`), described in plain words:

```
- title: the document title or a section / paragraph heading
- text: a paragraph or block of body text, a list item, an abstract or a reference entry
- abandon: page furniture: running header, footer, page number, page footnote or margin note
- figure: a picture, photo, chart, diagram, drawing or code listing
- figure_caption: the caption of a figure
- table: a table (the whole grid)
- table_caption: the caption or title of a table
- table_footnote: a note printed right under a table that belongs to that table
- isolate_formula: a displayed mathematical formula on its own line(s)
- formula_caption: the number of a displayed formula, such as (1)
```

Qwen2.5-VL (system `You are a helpful assistant`; user = this text, then the image):

```
Outline the position of every layout element on this document page and output all the coordinates in JSON format.
Give each element a label from this list, and use no other label:
<the ten lines above>
Output one JSON list with one object per element: {"bbox_2d": [x1, y1, x2, y2], "label": "<label>"}. Give separate
boxes to separate paragraphs, headings and captions. Cover every element on the page, from top to bottom.
```

InternVL3 (default system message; user):

```
<image>
Please detect and label all layout elements in the following document page and mark their positions.
Use only these labels:
<the ten lines above>
Answer with one line per label: <ref>label</ref><box>[[x1, y1, x2, y2], [x1, y1, x2, y2], ...]</box>, with
coordinates normalised to 0-1000. Give separate boxes to separate paragraphs, headings and captions. Cover every
element on the page.
```

(The real strings have no line breaks inside sentences; see `prompts.py`.)

**Decoding:** greedy (`do_sample=False`), `max_new_tokens=4096`, bf16. A page that reaches the cap is counted
(`hit_token_cap`) and parsed with salvage.

## Parsing (`parse_vlm.py`, `convert_odb.py`)

- Every raw answer is stored unchanged (`raw/<page>.json`), then parsed. Status per page:
  - `ok`: the documented format parsed as a whole (Qwen: `json.loads`, else `ast.literal_eval`, after removing a
    code fence; InternVL: every `[a, b, c, d]` in the answer sits inside a `<ref>…</ref><box>…</box>` pair);
  - `salvaged`: whole-answer parsing failed (typically cut at the token cap, or stray boxes), but complete elements
    were recovered by regex;
  - `empty`: parsed, no element; `unparsable`: nothing recovered; `error`: the model call failed.
  Unparsable pages count as failed in the parse rate and as pages with no boxes in the scoring.
- Coordinates: Qwen `x * W / input_width`, `y * H / input_height`; InternVL `x * W / 1000`, `y * H / 1000`
  (W, H = image size as read by PIL without EXIF rotation, the frame of the OmniDocBench GT).
  Reversed corners are swapped, boxes clipped to the image, boxes under 1 px wide or high dropped; all counted.
- Labels: the ten class names are used as is after lower-casing (`label_in_list` rate). A short synonym table
  (`convert_odb.SYNONYMS`, e.g. `header` → abandon, `equation` → isolate_formula) catches near misses and is counted
  separately. A bare `caption` / `footnote` uses E-B6-01's nearest-table-or-figure rule. Anything else is dropped and
  listed in `unknown_labels`.
- Exact duplicates (same class and box to 1 px) are dropped: they come from repetition loops.
- **Scores.** The VLMs give no confidence, so every box gets score 1.0, as for MinerU2.5 and dots.ocr in E-B6-01.
  COCO AP sorts detections by score; with all scores tied, the precision–recall curve has no ranking to exploit
  (order = output order), so AP is close to "precision at the model's single operating point × recall reached",
  and low-confidence boxes cannot be pushed to the tail. This lowers AP against detectors that keep scores
  (PaddleOCR-VL, GLM-OCR), and AP50/AP75 differences mostly reflect box precision. The toolkit also keeps at most
  100 boxes per page (mmeval `proposal_nums=(1, 10, 100)`), in output order when scores tie.

## Data and scoring

- **Probe:** `probe/pages` (60 pages, `probe/manifest.csv`), no GT. Outputs: parse rate, boxes per page, labels,
  seconds per page, peak memory; 4 overlay sheets (Qwen | InternVL) with credits.
- **OmniDocBench v1.5** (1,355 pages, research-only terms, see E-B6-01 README "Licences"), restored from our Drive
  archive: `python scripts/drive_catalog.py get ds-omnidocbench --dest $DATA_ROOT/_work/E-B6-02/odb` (stream md5
  checked; `OmniDocBench.json` sha256 `90a4cf46…a51c`, 1,355 images). No page image goes into the repo.
- Scoring: E-B6-01's `odb_layout_eval.py` with `experiments/E-B6-01/layout_detection.yaml` (official v1_5 config,
  `detection_dataset` loader because 374 images are `.png`; identity `pred_cat_mapping`; official `refernece` typo
  kept), toolkit commit `59b103c4`, venv `omnidocbench` from the toolkit `requirements.txt` (Python 3.10).
  Prediction format = E-B6-01's (`page_info.image_path` + `layout_dets` with `category_type`, `poly`, `score`).
- **Page budget rule:** if a full 1,355-page run of one model would exceed 6 GPU-hours (from a 20-page smoke
  test), a fixed random subset is used: seed 0, stratified by `page_attribute.data_source` (proportional, largest
  remainder; `select_pages.py`). The E-B6-01 parser predictions (Drive: `datasets/omnidocbench/omnidocbench.tar.zst`
  for PaddleOCR-VL, `experiments/E-B6-01/E-B6-01-parsers-outputs.tar.zst` for the other three) are then re-scored on
  the same pages (`TARGET=odb-score-eb601`), so the comparison stays like for like.

## Decisions taken during the runs (2026-12-17)

- **Subset.** Qwen2.5-VL smoke test on 20 stratified pages: 647.9 GPU-s, 32.4 s/page, 4 of 20 pages at the token cap
  (repetition loops, ~115 s each) → about 12 GPU-hours for 1,355 pages, over the 6-hour limit. Both models were
  therefore run on the **fixed 400-page subset** (seed 0, stratified: PPT2PDF 71, academic_literature 38, book 52,
  colorful_textbook 41, exam_paper 54, magazine 41, newspaper 45, note 34, research_report 24). Qwen then took
  5.6 GPU-hours on these 400 pages (newspapers ~120–200 s each).
- **InternVL3 output format.** In the 4-page smoke test InternVL3-8B never wrote `<ref>`/`<box>`; it wrote
  `- label: [x1, y1, x2, y2]` lines, copying the shape of the label list. The prompt was **not** changed (it was fixed
  before the runs and Qwen had already run with it). Instead `parse_vlm.parse_label_lines` was added before the full
  InternVL runs; answers parsed that way count as `salvaged`, so the strict parse rate still shows the format failure.
- **Score sensitivity.** Besides the main result (every box 1.0), `SCORE_MODE=order` scores box *k* of a page as
  1/(1+k), so COCO ranks earlier boxes first (repetition loops come last). Reported as a sensitivity row only.
- Typos are not mapped after the fact: e.g. InternVL's `isolateate_formula` stays an unknown label (dropped).

## Results (2026-12-17/18)

- Probe: `runs/20261217-experimenter-vlm-grounding-probe/` (table.md, notes.md, 4 overlay sheets).
- OmniDocBench, 400 pages: `runs/20261217-experimenter-vlm-grounding-omnidocbench/`. Layout mAP: Qwen2.5-VL-7B 3.5,
  InternVL3-8B 0.2, against 37.1–48.5 for the E-B6-01 parser layout stages on the same pages.
- Raw outputs: Drive `experiments/E-B6-02/E-B6-02-outputs.tar.zst` (2,592,576 B, md5 `9621035317009f9bbb7ebac9ac1fce10`).

## Running (DGX, GPU 2)

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
cd $KB_ROOT/experiments/E-B6-02
PART=odb SKIP_TOOLKIT=1 bash setup.sh                     # OmniDocBench data only
MODEL=qwen bash setup.sh                                  # venv + Qwen weights (~16 GB)
MODEL=qwen GPU_ID=2 TARGET=probe bash run.sh
MODEL=qwen GPU_ID=2 TARGET=odb LIMIT=20 SUBSET=20 bash run.sh   # smoke, time estimate
MODEL=qwen GPU_ID=2 TARGET=odb SUBSET=400 bash run.sh     # or SUBSET=0 for all pages
rm -rf $DATA_ROOT/_weights/Qwen2.5-VL-7B-Instruct         # then the same for MODEL=internvl
PART=odb bash setup.sh                                    # toolkit checkout + venv (scoring)
MODEL=qwen TARGET=odb-score SUBSET=400 bash run.sh; MODEL=internvl TARGET=odb-score SUBSET=400 bash run.sh
TARGET=odb-score-eb601 SUBSET=400 bash run.sh             # E-B6-01 parsers on the same pages
TARGET=report SUBSET=400 bash run.sh                      # metrics.json + table.md
```

The venv `$DATA_ROOT/_envs/e-b6-02` is layered on `_envs/e-b2-04-doclayout-yolo` (Python 3.10, torch
2.4.1+cu121, transformers 4.57.6, which supports Qwen2.5-VL natively): a `.pth` file adds the base venv's
site-packages, and only `qwen-vl-utils==0.0.14` (+ `av`), `accelerate` and `einops` are installed on top.
`--system-site-packages` alone would expose `/usr/lib/python3` packages, not the base venv's.

## Files

| File | What |
| --- | --- |
| `prompts.py` | label list, class descriptions, the two prompts |
| `vlm_infer.py` | inference (both models), resume, per-page raw records and timings |
| `parse_vlm.py` | parsing of both output formats, rescaling, clipping |
| `convert_odb.py` | label mapping, duplicates, OmniDocBench prediction JSON, conversion stats |
| `select_pages.py` | probe page list; OmniDocBench page list and the seed-0 stratified subset |
| `probe_report.py` | probe per-page.csv, metrics.json, table.md, example sheets |
| `odb_report.py` | OmniDocBench metrics.json and table.md, with the E-B6-01 parsers |
| `setup.sh`, `run.sh` | environment, weights, data; the runs |

## Sources

- Qwen2.5-VL-7B-Instruct model card at `cc594898` (`https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct`), sections
  "Quickstart", "Using 🤗 Transformers to Chat", min/max_pixels notes.
- Qwen2.5-VL spatial-understanding cookbook: `https://github.com/QwenLM/Qwen3-VL/blob/f61c3cdcffac3aa3dba0bde01c9763b87db0dccb/cookbooks/spatial_understanding.ipynb`.
- InternVL3-8B model card at `853e3a79` (`https://huggingface.co/OpenGVLab/InternVL3-8B`), "Quick Start" (`load_image`,
  `dynamic_preprocess`, `chat`, `batch_chat`), "License"; remote code `modeling_internvl_chat.py`, `conversation.py`.
- InternVL docs, chat data format (grounding): `https://internvl.readthedocs.io/en/latest/get_started/chat_data_format.html`.
- InternVL grounding evaluation: `https://github.com/OpenGVLab/InternVL/blob/2410d1dbf208f0e799459aff9376e5747dbf41a2/internvl_chat/eval/refcoco/evaluate_grounding.py`.
- OmniDocBench toolkit v1_5 `configs/layout_detection.yaml` at `59b103c4`; E-B6-01 README for the loader and format.
- HF API for revisions and licences: `/api/models/<repo>`.
