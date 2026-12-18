# E-B4-03 — reading order on historical documents

> **Budget:** about 13.5 GB of downloads in total: TextBite test 1.19 GB, OCR-D-LAYOUT-GT-DTA 4.93 GB, cBAD 2019 4.67 GB, AraMS-28k 2.04 GB (gated), LayoutReader weights 0.71 GB. Peak disk is about 23 GB while the archives sit beside their extracted copies. The default run is expected to need **about 1.5–4.5 GPU-hours** in total (UNVERIFIED), almost all of it PaddleOCR-VL on at most 500 pages per dataset. Both figures are under the 50 GB / 6 GPU-hour limits. A PaddleOCR-VL run on every page (about 7,000 pages) could go over 6 GPU-hours, so `run.sh` refuses it unless `ALLOW_LONG_PVL=1` is set.
>
> **Licence gates (HANDOVER rule 7.5):**
> - AraMS-28k (the only Arabic-script dataset that qualified) is CC BY-NC-SA 4.0. It is downloaded only with `ACCEPT_ARAMS=1`.
> - The layout-only LayoutReader weights (`hantian/layoutreader`) and their helper code are also CC BY-NC-SA 4.0. They are installed only with `ACCEPT_LAYOUTREADER_NC=1`.
> - Without these two flags the pack still runs: three Latin-script datasets, the rule-based methods and PaddleOCR-VL.

This pack is row `E-B4-03` in `resources/experiments.csv` (approved 2026-11-28, machine DGX, tier T2).

## Question

The input is a historical page together with its ground-truth (GT) regions or lines. How well do rule-based orderings, a layout-only LayoutReader and the PaddleOCR-VL parser recover the annotated reading order? Because the GT geometry is given, detection errors are kept out of the comparison. PaddleOCR-VL is the one exception: it orders its own blocks, so it is scored on the GT items it matches.

## Re-run needed: LayoutReader (2026-12-18)

`layoutreader_infer.py` read the port's output the wrong way round until 2026-12-18. `parse_logits` returns `orders[k]` = the input box read k-th (the port's own `v3/eval.py` and training labels; checked in E-B4-02, `runs/20261217-experimenter-layoutreader-readingbank/notes.md`). The script sorted the boxes by `orders` instead, which gives the inverse permutation. On ReadingBank the wrong reading scores BLEU 0.5405 against 0.8169 for the right one.

- Affected rows: r-0221, r-0222 (TextBite), r-0229, r-0230 (OCR-D-DTA), r-0237, r-0238 (AraMS-28k), all from `runs/20261201-experimenter-reading-order-historical-layoutreader`. Rules and PaddleOCR-VL rows are not affected.
- Fixed in `gather_order()`; `test_layoutreader_order.py` checks it and fails on a non-permutation.
- Re-run LayoutReader only (rules are cheap and repeat as a check; PaddleOCR-VL is skipped):

```bash
cd $KB_ROOT/experiments/E-B4-03
ACCEPT_ARAMS=1 ACCEPT_LAYOUTREADER_NC=1 bash setup.sh     # rebuilds the ro-layoutreader venv and data if deleted
DATASETS="textbite ocrd-dta arams" SKIP_PVL=1 GPU_IDS="0" bash run.sh
```

- Check that the rule rows equal r-0215..r-0220, r-0223..r-0228 and r-0231..r-0236 exactly (same data), then propose new `layoutreader` rows that supersede the six above, with the old ids named in `conditions`.
- Optional: `DATASETS=cbad2019 CBAD_SPLITS=test` for the silver check (its order is a tool's export order, so it stays out of any gold comparison).

## Quick start (DGX)

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
bash $KB_ROOT/experiments/E-B6-01/setup.sh      # only if the PaddleOCR-VL venv/weights are not there yet;
                                                # it stops at its own OmniDocBench licence gate, which is fine
cd $KB_ROOT/experiments/E-B4-03
bash setup.sh                                   # add ACCEPT_ARAMS=1 and/or ACCEPT_LAYOUTREADER_NC=1 once approved
LIMIT=20 GPU_IDS="0" bash run.sh                # smoke test: 20 pages per dataset, folder ...-smoke20
GPU_IDS="0 1 2" bash run.sh                     # full run; PaddleOCR-VL pages are split over the 3 GPUs
```

`run.sh` options, all set through the environment:

| Option | Default | Meaning |
| --- | --- | --- |
| `DATASETS` | every dataset present under `$DATA_ROOT` | any of `textbite ocrd-dta cbad2019 arams` |
| `LIMIT` | 0 (all pages) | first N pages per dataset; also caps the PaddleOCR-VL pages |
| `GPU_IDS` | `0` | LayoutReader runs on the first id; PaddleOCR-VL starts one process per id |
| `SKIP_RULES`, `SKIP_LR`, `SKIP_PVL` | 0 | skip a method family |
| `PVL_MAX_PAGES` | 500 | PaddleOCR-VL pages per dataset, picked by the lowest SHA-1 of `<dataset>/<page_id>`. 0 = all, which needs `ALLOW_LONG_PVL=1` |
| `PVL_IOU` | 0.5 | IoU threshold for matching PaddleOCR-VL blocks to GT items |
| `CBAD_SPLITS` / `ARAMS_SPLITS` | `test` | e.g. `train,eval,test` / `all` |
| `RESUME=1` | 0 | reuse the run folder; PaddleOCR-VL pages already done are skipped |

**Outputs**

`$KB_ROOT/runs/<YYYYMMDD>-experimenter-reading-order-historical[-smokeN]/` holds:
- `config.yaml`, `command.txt`, `env.txt`, `log.txt`;
- `metrics.json`: every dataset, with its method table, data stats, runtimes and peak GPU memory;
- `metrics_<dataset>.json`, `data_stats_<dataset>.json`;
- `notes.md`, `paddlex_pipeline_config.yaml`, `gpu_mem_baseline.csv`;
- `examples/examples.jsonl`: 3 pages per dataset, with GT and predicted orders as ids.

Large outputs stay outside the repository, in `$DATA_ROOT/_preds/E-B4-03/<run-id>/`: prepared pages, all predictions, per-page scores and the raw PaddleOCR-VL JSON.

## Data

Every candidate was checked on its official page on 2026-11-28. Three datasets qualify without an owner gate, and a fourth (AraMS-28k) qualifies with one.

### Datasets that qualify

| Dataset | What the GT orders | Licence | Size used | Pages scored | Quality | Where it was read |
| --- | --- | --- | --- | --- | --- | --- |
| **OCR-D-LAYOUT-GT-DTA** v1.0 (Zenodo 19348674, 2026-03-31) | PAGE regions with a PAGE `ReadingOrder` | CC-BY-SA-4.0 | `batches.tar.gz` 4,928,471,444 B (md5 `416ad39b…`) | 4,413 (22 batches, historical German prints) | gold | Zenodo API `records/19348674` (files, licence); `OCR-D-LAYOUT-GT-DTA.md` in the record ("for these pages, PAGE-XML files with regions and reading order are provided"; pages "manually checked using the open-source tool LAREX … and corrected where necessary"); `OCR-D-LAYOUT-GT-DTA-filelisting.csv` (4,413 xml + 4,413 jpg under `batches/batch_01…22/`) |
| **TextBite** v1.0.2 (Zenodo 15746283, 2025-06-26) | boxes, linked by directed relations = a **partial order** | CC-BY-4.0 | test only: `coco/test.json` + 964 images = 1,190,959,047 B compressed, fetched by range requests from the 11,699,948,641 B zip | 840 of 964 test pages (124 have no relation) | gold | Zenodo API `records/15746283`; GitHub `DCGM/textbite-dataset` README; arXiv 2503.16664 Sec. 3, 3.2, 4.2; central directory of the zip; `coco/test.json` (5,395,879 B, read once for this check) |
| **cBAD 2019** (Zenodo 3568023) | PAGE regions, *if* the files hold a `ReadingOrder` (UNVERIFIED) | CC-BY-4.0 | zip 4,667,928,667 B (md5 `17f28f57…`) | test split, 1,511 PAGE files (train 755, eval 755 also present) | **silver**, scored separately | Zenodo API `records/3568023` ("PAGE XMLs with annotated text regions and baselines"); central directory of the zip; READ-BAD paper arXiv 1705.03311 Sec. II.C |
| **AraMS-28k** (HF `Archatext/AraMS-28k` @ `23ef0913…`) | lines: main lines by `line_idx` plus confident margin insertion anchors = partial order; right-to-left script | **CC BY-NC-SA 4.0 (gated: `ACCEPT_ARAMS=1`)** | `AraMS-28k.zip` 2,042,258,305 B (sha256 `376c1e19…`) | test books `book_09`, `book_03`, `book_05` (page count UNVERIFIED) | gold (human review) | HF API `api/datasets/Archatext/AraMS-28k` (cardData.license, tree); GitHub `ArchaText/AraMS-28k-Dataset` @ `6041ed2`: README, `DATASHEET.md`, `schema/line_record.schema.json`, `splits/splits.json`, `scripts/htr_builder/builder.py` |

What each GT really contains, and how it is scored:

**OCR-D-LAYOUT-GT-DTA**
- Each `ReadingOrder` is read as a tree of `OrderedGroup` / `UnorderedGroup` (and their `…Indexed` forms, children sorted by `@index`).
- In an ordered group, every leaf of child *i* precedes every leaf of child *j* > *i*. An unordered group adds no relation between its children (only inside them).
- References to unknown regions and duplicate references are dropped and counted in `data_stats_*.json`.
- Regions outside the `ReadingOrder` (images, separators) are not items.
- The dataset description says the pages were checked in LAREX. It does not say in so many words that the *reading order* was checked, so this is called gold by owner decision (see below).

**TextBite**
- `relations` link consecutive boxes *within one segment* (arXiv 2503.16664 Sec. 4.2: "only defined between consecutive regions rather than all regions within a segment"). Titles are linked to their text blocks (Sec. 3.2).
- There is **no page-level order between segments**. Only the transitive closure of the relations is scored; unrelated segments may come in any order.
- Measured on `coco/test.json` (2026-11-28):
  - 16,397 boxes and 4,113 relations, giving 5,943 ordered pairs after closure;
  - relation types: title→text 2,032, text→text 1,338, title→title 740, text→title 3;
  - 18 pages have a box with more than one successor or predecessor (out-degree up to 7). These components give pairs but no chain for the edit distance.
- Annotated by people in Label Studio. The test part was "manually checked and corrected" by researchers (Sec. 3.2).
- `textbite-test-labels.zip` (218 MB, pixel labels for the segmentation metric) is not needed.

**cBAD 2019 (silver)**
- The record and the READ-BAD paper describe annotated regions and baselines (DigiTexx, then a review by two operators). Neither mentions reading order.
- Any `ReadingOrder` in these files is therefore treated as a tool export, and the dataset is labelled silver and scored on its own.
- `ro_data.py` records per page whether the order equals the XML document order (`pages_ro_equals_xml_order`) and the PAGE `Creator` (`creator:*`), so `notes.md` can say what the order probably is.
- Pages without a `ReadingOrder` are skipped and counted.
- Whether the files hold `ReadingOrder` at all is **UNVERIFIED**, because no PAGE file was opened. If none do, the dataset reports 0 pages and the run stops with a clear error for it.

**AraMS-28k**
- `DATASHEET.md`: "`line_idx` gives the top-to-bottom reading order for main-text lines". For margin lines with a confident anchor, `margin_anchor.line` "links the margin line to the main-text line after which it logically inserts".
- 189 of 629 margin lines are anchored. Unanchored margin lines are in the input but are not ordered, by design.
- Lines marked `review.deleted` are dropped.
- Main lines form the chain for the edit distance. An anchor adds main *k* → margin → main *k*+1.
- Whether `margin_anchor.line` is the main line's `line_idx` or its rank among main lines is **UNVERIFIED**. The loader resolves it with the anchor's `before` text and counts each outcome (`anchor_resolved_*`).

### Candidates dropped

| Candidate | Why dropped | Where it was read |
| --- | --- | --- |
| Muharaf PAGE XML (Zenodo 21453896, CC-BY-NC-SA-4.0, approved by the owner) | Its `ReadingOrder` is **generated by a geometric sort**, not annotated. The converter `json_to_xml.py` (GitHub `MehreenMehreen/xml_converter` @ `db2f24a`, lines 641–696 and 1009–1024) sorts regions by centre `(y, -x)` within above/main/below groups and writes that as `OrderedGroup`. The deposit only changed the baselines (record description). The Muharaf paper (arXiv 2406.09630 v2, Sec. 4–5, App. A) describes no reading-order annotation. Scoring rules against a rule would be circular. | Zenodo API `records/21453896` and `records/11492215`; `MehreenMehreen/muharaf` readme; the converter source |
| BADAM (Zenodo 3274428) | Baselines only, annotated with labelme (paper arXiv 1907.04041, "Data"). No reading-order annotation is described, so any PAGE order would be a converter export. Licence mismatch: Zenodo says CC-BY-SA-4.0, the paper says "CC-BY SA 2.0". | Zenodo API; arXiv 1907.04041 PDF |
| HJDataset | Its reading orders are **generated by rules** ("we construct the reading orders based on Japanese reading rules", Sec. 4.3, arXiv 2004.08686). Images are released only through a request form "due to some copyright issues", and the repository has no licence. | GitHub `dell-research-harvard/HJDataset` README; arXiv 2004.08686 |
| HYEpress-RO (historical Armenian newspapers) | No licence in the paper or the repository (card `cards/datasets/hyepress-ro.md`). | that card |

Not checked here but worth a lead: "Historical Newspapers Ground Truth" (Zenodo 2583866, CC0, 50 Berlin State Library pages, PAGE GT from Europeana Newspapers). Whether it holds an annotated `ReadingOrder` is unknown.

## Methods

The same pages, the same GT items and the same metric code are used for every method (HANDOVER 8.6, rule 6).

**Leak guard.**
- Items are shuffled per page (seed = SHA-1 of the page id) before any method sees them.
- Methods use only the boxes, never the ids (PAGE ids are often numbered in reading order).
- Ties are broken by the shuffled position.

### 1. Rule-based (CPU, `ro_rules.py`, our own code)

| Method | Rule |
| --- | --- |
| `naive` | Sort by (top y, left x). |
| `xycut` | Recursive XY-cut on the GT boxes. Split at every gap of the y-projection (bands, top to bottom). Where there is none, split at every gap of the x-projection (columns, left to right). Where neither exists, use `naive`. |
| `columns` | Column-aware. Boxes no wider than 1.6 × the median width are grouped into columns: connected components of x-overlap ≥ 0.3 × the narrower width. Wider boxes that overlap two or more columns are "spanning": they cut the page into bands. Output is, for each band: its columns left to right, each column top to bottom, then the spanning box. |
| `*-rtl` | The same three rules after mirroring x, for right-to-left scripts. They run on every dataset; on the Latin sets they act as a sanity check. |

No official implementation was used. The two constants (1.6 and 0.3) are our choice and are recorded in `config.yaml`.

### 2. LayoutReader (GPU)

**Official release (not run).**
- Source: `microsoft/unilm/layoutreader` README (repository licence MIT, GitHub API).
- It installs Python 3.7, PyTorch 1.7.1, NVIDIA apex and transformers 2.10.0.
- Its released checkpoint is `zilongwang/layoutreader-base`: HF card licence apache-2.0, revision `61c82595…`, architecture `LayoutlmForSequenceToSequence`. This is the full LayoutLM model that encodes **word tokens and their boxes**.
- The README reports a "LayoutReader (layout only)" setting (Avg. page-level BLEU 0.9732 on ReadingBank), but no layout-only checkpoint is released.
- Our GT has no text for most items (none for cBAD, and only OCR from another tool for TextBite). Feeding the released model blank tokens would put it far outside its training conditions.
- **So the official model cannot be run fairly layout-only, and it is not run.** Running it would need text per region, which is a different experiment.

**What is run: `hantian/layoutreader`** (revision `629be376…`, `model.safetensors` sha256 `9df7c046…`).
- It is a third-party, layout-only port: `LayoutLMv3ForTokenClassification` fine-tuned from `microsoft/layoutlmv3-large` on ReadingBank, with boxes only. Code: GitHub `ppaanngggg/layoutreader`, now `FreeOCR-AI/layoutreader`, commit `3b46ee8`.
- **Licence: CC BY-NC-SA 4.0** (HF card metadata and the repository `LICENSE`), behind the `ACCEPT_LAYOUTREADER_NC=1` gate.
- Usage is from that README, "How to use?": `boxes2inputs`, `prepare_inputs`, `parse_logits` from `v3/helpers.py`.
  - The file is downloaded at the pinned commit (sha256 `21550570…`), not copied into this repository.
  - Boxes are scaled to 0–1000 by page size.
  - At most 510 boxes per page (`MAX_LEN` in `helpers.py`); larger pages are skipped and counted.
- Input order: our `naive` order, matching the README's "left-to-right and top-to-bottom" source order.
- Output: `orders[k]` is the input box read k-th, so the prediction is `[feed_ids[j] for j in orders]` (fixed 2026-12-18; see "Re-run needed" above).
- `layoutreader-mirror` mirrors x first, for right-to-left pages.
- It is labelled in the results as a LayoutReader-style layout-only model, not as Microsoft's checkpoint.

### 3. PaddleOCR-VL (GPU, reusing E-B6-01)

- The pipeline is PaddleOCR 3.7.0, `pipeline_version="v1"` (PP-DocLayoutV2 + PaddleOCR-VL-0.9B).
- It uses the E-B6-01 venv `$DATA_ROOT/_envs/vlm-parser-paddleocr-vl` and the E-B6-01 weights, whose checksums `setup.sh` re-checks. Nothing is reinstalled.
- Orientation classification and unwarping are off, so the geometry matches the GT image.
- **Order:** the index in `parsing_res_list`. `PaddleOCR-VL.en.md` (v3.7.0, result description) says: "The list order is the reading order after parsing". The `block_order` field is kept only as a diagnostic.
- **Matching:**
  - GT items are matched one-to-one to PaddleOCR-VL blocks, greedily by IoU (highest first, IoU ≥ 0.5).
  - The GT is restricted to the matched items (the induced sub-order), and the order of those items is scored.
  - The **match rate** (matched GT items / GT items) is reported with it.
  - For a fair reference, `naive@pvl-matched` and `columns@pvl-matched` (plus `-rtl` on Arabic pages) order exactly the same matched subsets.
- `merge_layout_blocks` keeps its default (True: cross-column boxes are merged, which lowers the match rate). This is noted, not changed.
- Pages: at most `PVL_MAX_PAGES` per dataset (deterministic sample).

## Metrics (`ro_metrics.py`, our own, unit-tested)

The GT is a partial order: transitively closed pairs "a before b", plus chains (totally ordered sequences). Only GT-ordered pairs count; pairs the GT leaves open are ignored.

| Metric slug | Definition | Range |
| --- | --- | --- |
| `kendall-tau` | (C − D) / (C + D) over GT pairs; for a total order this is the usual Kendall tau, 1 − 4·inversions / (n(n−1)) | −1…1, higher is better |
| `kendall-tau-distance` | D / (C + D), the normalised Kendall tau distance | 0…1, lower is better |
| `ro-edit-distance` | Σ Levenshtein(prediction restricted to chain, chain) / Σ chain length, over GT chains of length ≥ 2 | 0…1, lower is better |
| `exact-order-rate` | share of pages with D = 0 (for a total order: the prediction equals the GT) | 0…1 |

How the partial orders are scored:
- PAGE `UnorderedGroup` children are not compared with each other.
- The edit distance uses only maximal fully ordered (sub)groups.
- TextBite edit distance uses only relation components that form a simple path.
- AraMS-28k edit distance uses only the main-line chain.

Aggregation:
- Means are over pages (macro). Pooled ("micro") values are also given.
- Pages with no GT pair are not scored (`pages_no_pairs`).
- These slugs have no `cards/metrics/` card yet; `kendall-tau-distance` is already linked from `cards/datasets/hyepress-ro.md`.

Tests: `python3 -m unittest test_ro_metrics test_ro_rules_data` (30 tests). The cases are tiny and hand-checked: identity, reversal, one swap, the tau formula, unordered groups, independent chains, a TextBite-style branch, cycles, restriction, aggregation, PAGE parsing with indexed and nested groups, the AraMS anchors, PaddleOCR-VL matching, and the rules on a two-column page. `setup.sh` and `run.sh` both run them.

## Environments

| Venv (under `$DATA_ROOT/_envs/`) | Pins | Used for |
| --- | --- | --- |
| `ro-eval` | pip 24.3.1, pyyaml==6.0.2; everything else is the standard library | data preparation, rules, matching, scoring, `config.yaml` |
| `ro-layoutreader` | torch==2.5.1 (PyPI CUDA 12.4 wheel, or `TORCH_INDEX_URL`), transformers==4.57.6, huggingface-hub==0.36.2, numpy==1.26.4 | LayoutReader. Same torch/transformers pins as E-B2-02. `LayoutLMv3ForTokenClassification` is in transformers. The model config has `visual_embed: false`, so no image input is needed |
| `vlm-parser-paddleocr-vl` | from E-B6-01 (paddlepaddle-gpu 3.2.1, paddleocr[doc-parser] 3.7.0) | PaddleOCR-VL |

## GPU, time, disk

| Item | Estimate | Basis |
| --- | --- | --- |
| GPUs | 1 to 3. LayoutReader uses 1; PaddleOCR-VL uses 1 process per GPU in `GPU_IDS` | |
| VRAM | **UNVERIFIED**, expected far below 32 GB. LayoutReader is 713 MB of bf16 weights at batch 1. PaddleOCR-VL weights are 1.92 + 0.21 GB | `run.sh` samples `nvidia-smi` every 5 s; peaks go to `metrics.json` |
| Rules + scoring (CPU) | **UNVERIFIED**: minutes. All TextBite test pages took a few seconds here | local check below |
| LayoutReader | **UNVERIFIED**: well under 1 GPU-hour for about 7,000 pages × 2 variants (one forward pass per page) | `metrics.json` `layoutreader_runtime.s_per_page_mean` |
| PaddleOCR-VL | **UNVERIFIED**: about 1.5–4.5 GPU-hours for the default ≤ 2,000 pages (≤ 500 × 4 datasets), less wall time with 3 GPUs | E-B6-01's own estimate of 1–3 h per 1,355 pages, native backend (also UNVERIFIED) |
| Disk | downloads 13.5 GB; peak about 23 GB with `KEEP_ARCHIVES=0`; predictions < 1 GB (**UNVERIFIED**) | sizes above |

Run `LIMIT=20` first and extrapolate from `s_per_page_mean`.

## What success looks like

- `metrics_<dataset>.json` has every method with `pages_scored` > 0 and `pred_rows_invalid` = 0.
- PaddleOCR-VL has a match rate.
- `data_stats_*.json` explain every skipped page or reference.
- cBAD 2019 sits in its own silver block of `metrics.json` and `notes.md`.
- No reported number is entered here; comparisons come later through `read_paper` leads.

## Known risks

1. **TextBite measures only within-segment order.** Most of its relations link a title to the block below it; the column jumps are in the text→text links.
2. **The cBAD order may be meaningless.** If it equals the XML order on most pages, report it as such.
3. **PaddleOCR-VL is scored on a subset.** A low match rate makes its tau optimistic. Compare it only with the `@pvl-matched` rows.
4. **The LayoutReader port is out of domain.** It was trained on modern Word documents (ReadingBank) at span level, while the input here is historical regions or lines.
5. **The rule constants are ours.** The column rule depends on 1.6 / 0.3.
6. **The OCR-D tarball layout is unknown.** The internal folder layout is **UNVERIFIED**; the loader finds `batches/**/*.xml` at any depth.

## UNVERIFIED items (also marked in the scripts)

- Whether cBAD 2019 PAGE files contain `ReadingOrder`, and who made it.
- The AraMS-28k anchor index convention; the number of test pages; the zip's internal layout (found by `*_unified.json` glob; the `bounding_box` dict form follows the schema).
- The OCR-D `batches.tar.gz` folder layout.
- That the saved PaddleOCR-VL JSON keeps `parsing_res_list` with `block_bbox` in image pixels. The wrapped `{"res": …}` and bare forms are both accepted, as in E-B6-01.
- That transformers 4.57.6 loads the `hantian/layoutreader` checkpoint (saved with 4.34.0) without warnings. Check `log.txt`.
- That Zenodo honours `curl -C -` resume. It honoured range requests for the TextBite central directory on 2026-11-28.
- All runtimes, VRAM and disk use for predictions.

## Decisions for the owner

1. **AraMS-28k** (CC BY-NC-SA 4.0) is the only qualifying Arabic-script set, so without it the right-to-left variants are not tested on real right-to-left pages. Approve with `ACCEPT_ARAMS=1`.
2. **LayoutReader:** approve the CC BY-NC-SA 4.0 layout-only port (`ACCEPT_LAYOUTREADER_NC=1`). The other option is to drop LayoutReader from this experiment, because the official checkpoint needs text.
3. **TextBite version:** the brief named record 15113923 (v1.0.1, 2025-03-31). The dataset README now links v1.0.2 (15746283, 2025-06-26, a different zip md5), and this pack uses v1.0.2.
4. **OCR-D-LAYOUT-GT-DTA as gold:** the pages were checked in LAREX, but the description does not say that the reading order itself was checked. Keep it as gold, or relabel it.
5. **Muharaf** was approved but is dropped, because its reading order is generated by a geometric sort.
6. **PaddleOCR-VL page budget:** 500 pages per dataset by default. To run all pages, set `PVL_MAX_PAGES=0 ALLOW_LONG_PVL=1`.

## What was tested here (no GPU, no dataset download)

- `bash -n setup.sh run.sh`; `python3 -m py_compile` on every `.py`; the 30 unit tests pass (Python 3.11, standard library).
- `ro_data.py` (TextBite) → `ro_rules.py` → `score.py` ran on the real TextBite `coco/test.json` (964 pages, read once with a range request). The full `run.sh` ran with `SKIP_PVL=1 LIMIT=50` on that file plus a synthetic OCR-D-style PAGE file. All run-folder files were written.
- `textbite_zip.py plan` read the live zip's central directory (25,353 members).
- Nothing that needs torch, Paddle or a GPU was run. No dataset archive was downloaded.

## Sources

**Datasets**
- Zenodo API: `https://zenodo.org/api/records/{15746283,15113923,19348674,3568023,3274428,21453896,11492215,2583866}`, plus `…/15113923/versions`.
- OCR-D: `https://zenodo.org/api/records/19348674/files/OCR-D-LAYOUT-GT-DTA.md/content` and `…/OCR-D-LAYOUT-GT-DTA-filelisting.csv/content`.
- TextBite:
  - `https://github.com/DCGM/textbite-dataset` (README);
  - arXiv 2503.16664 (HTML v1, Sec. 3, 3.2, 4.2);
  - zip central directory via range requests on `https://zenodo.org/api/records/15746283/files/textbite-dataset.zip/content`.
- cBAD: zip central directory of `https://zenodo.org/api/records/3568023/files/READ-ICDAR2019-cBAD-dataset.zip/content`; READ-BAD: arXiv 1705.03311 v2, Sec. II.
- BADAM: arXiv 1907.04041 (PDF, "Data" and annotation sections).
- Muharaf:
  - arXiv 2406.09630 v2;
  - `https://github.com/MehreenMehreen/muharaf` readme;
  - `https://github.com/MehreenMehreen/xml_converter/blob/db2f24ab4b12788fd2dac546c70234d63b5e9d7f/json_to_xml.py`.
- HJDataset: `https://github.com/dell-research-harvard/HJDataset` README; arXiv 2004.08686 (abstract, Sec. 4.3–4.4).
- AraMS-28k:
  - `https://huggingface.co/api/datasets/Archatext/AraMS-28k` (cardData, sha `23ef0913232cec0a0c23bde075e5e5c005acab55`) and `/tree/main`;
  - `https://github.com/ArchaText/AraMS-28k-Dataset` @ `6041ed249ee596349c262a52b2c1497fa35cda6d` (README, DATASHEET.md, schema, splits, builder.py, image_utils.py).
- PAGE format: `https://github.com/PRImA-Research-Lab/PAGE-XML` (ReadingOrder group types).

**LayoutReader**
- `https://github.com/microsoft/unilm/tree/master/layoutreader` (README; installation, results table), repository licence MIT (GitHub API).
- `https://huggingface.co/zilongwang/layoutreader-base` (card, config).
- `https://github.com/FreeOCR-AI/layoutreader` @ `3b46ee82cd02dcea94ee4064152e5f4de91e205e` (README "How to use?", `v3/helpers.py`, `LICENSE`).
- `https://huggingface.co/hantian/layoutreader` @ `629be376d86fbab624ddc4020804a4e93b5515bc` (card licence, `config.json`, tree API for the sha256).

**PaddleOCR-VL**
- `experiments/E-B6-01/README.md` and its sources.
- `https://github.com/PaddlePaddle/PaddleOCR/blob/v3.7.0/docs/version3.x/pipeline_usage/PaddleOCR-VL.en.md`: two-stage description (top of the file); `parsing_res_list`, `block_bbox` and `block_order` (result description); `merge_layout_blocks` (parameter table).

**Pins**
- PyPI JSON for torch 2.5.1, transformers 4.57.6, huggingface-hub 0.36.2, numpy 1.26.4 and pyyaml 6.0.2 (all exist).
- Torch/transformers pairing as in `experiments/E-B2-02/README.md`.

Legacy hint read (rule 7.11, not a source): `legacy/docs/03_reading_order/reading_order_notes.md`. It gave only the idea of scoring partial orders per group. Nothing was copied from it.
