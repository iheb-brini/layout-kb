# E-B5-01 — Reproduce Table Transformer (TATR v1.0) on PubTables-1M test

> **Budget.** Approved for the DGX on 2026-12-17 (owner, batch 2). One GPU (GPU 3 on the DGX), at most 8 CPU
> processes. No download beyond the weights (restored from Drive) and the repository: the PubTables-1M test split
> was already local (`cards/datasets/pubtables-1m.md`). Measured: detection 0.36 GPU-hours, structure GPU phase
> 1.11 GPU-hours, GriTS on CPU (20,000 tables: 56 min with 8 processes; see "Subset").

## Question

Do the released PubTables-1M weights of Table Transformer reproduce the paper's table detection (AP, AP50, AP75,
AR) and table structure recognition (GriTS_Top, GriTS_Con, GriTS_Loc, AccCon, AdjCon, structure-object AP) numbers
on the PubTables-1M test split, scored with the repository's own evaluation code?

## Running

```bash
export KB_ROOT=/path/to/layout-kb DATA_ROOT=/path/with/space
cd "$KB_ROOT/experiments/E-B5-01"
bash setup.sh                                     # venv, code, weights (sha256), data counts, strict weight load
CUDA_VISIBLE_DEVICES=3 SMOKE=1 bash run.sh         # 200 pages + 200 tables (repository's --test_max_size 200)
CUDA_VISIBLE_DEVICES=3 STEPS=det bash run.sh       # full detection test split
CUDA_VISIBLE_DEVICES=3 STEPS=str TSR_SUBSET=20000 bash run.sh   # full structure inference + GriTS on 20,000 tables
```

Knobs: `SUBSET=N` (repository `--test_max_size N`, seeded random subset of images), `TSR_SUBSET=N` (GriTS on
`random.Random(0).sample` of the tables, sorted by id), `POOL` (GriTS processes, default 8), `DET_WORKERS` (6),
`STR_WORKERS` (2), `BATCH` (2, the config value; the evaluation loader uses `2*BATCH`).

## Files

| File | Purpose |
| --- | --- |
| `common.sh` | Paths, commit, weight revision and sha256. |
| `setup.sh` | venv `$DATA_ROOT/_envs/e-b5-01` (torch reused from `e-b2-04-doclayout-yolo` through a `.pth` file; installs PyMuPDF 1.21.1 and editdistance 0.6.2 only), clone at the pinned commit, weights from Drive `m-tatr` (fallback: HF at the pinned revision), sha256, test-split file counts, `strict=True` load of both checkpoints. |
| `run_eval.py` | Runs `src/main.py` `main()` unchanged under the `spawn` start method, after installing the hooks; writes the COCO stats of the same `COCOeval` to `<type>-coco-stats.json`. |
| `tatr_hooks.py` | Read-only hooks. Detection: dumps every prediction passed to `CocoEvaluator.update`. Structure: `eval_tsr_sample_defer` stores the exact inputs of `src/eval.py eval_tsr_sample` during the GPU phase; `eval_tsr_sample_saving` calls the original `eval_tsr_sample` and also writes GT and predicted cells (for E-B5-02) and AdjCon (`dar_con_original`, `dar_con_new` of `src/eval.py`). |
| `score_tsr.py` | CPU phase: original `eval_tsr_sample` on every stored table (multiprocessing pool, as in `evaluate()`), then `compute_metrics_summary` / `print_metrics_summary` of `src/eval.py`. |
| `summarize.py` | `metrics.json`, `table.md`, `config.yaml` (reported numbers hard-coded with their table references). |
| `run.sh` | Steps `det` and `str`; one run folder each. |

## Sources

| Item | Value | Where read (2026-12-17) |
| --- | --- | --- |
| Paper | B. Smock, R. Pesala, R. Abraham, "PubTables-1M: Towards comprehensive table extraction from unstructured documents", CVPR 2022; arXiv 2110.00061v3 | https://arxiv.org/abs/2110.00061v3 |
| Reported, detection | Table 3, row "TD / DETR": AP 0.966, AP50 0.995, AP75 0.988, AR 0.981 | paper p. 7 |
| Reported, structure objects | Table 3, row "TSR + FA / DETR": AP 0.912, AP50 0.971, AP75 0.948, AR 0.942 | paper p. 7 |
| Reported, TSR | Table 4, "Canonical / DETR": All AccCon 0.8138, GriTS_Top 0.9845, GriTS_Con 0.9846, GriTS_Loc 0.9781, AdjCon 0.9774; Simple 0.9468 / 0.9949 / 0.9938 / 0.9922 / 0.9893; Complex 0.6944 / 0.9752 / 0.9763 / 0.9654 / 0.9667 | paper p. 8 |
| Reported, released weights | README "Evaluation Metrics": detection DETR R18 AP50 0.995, AP75 0.989, AP 0.970, AR 0.985; structure TATR-v1.0 AP50 0.970, AP75 0.941, AP 0.902, AR 0.935, GriTS_Top 0.9849, GriTS_Con 0.9850, GriTS_Loc 0.9786, AccCon 0.8243 | https://github.com/microsoft/table-transformer/blob/16d124f616109746b7785f03085100f1f6247575/README.md |
| Code | microsoft/table-transformer @ `16d124f616109746b7785f03085100f1f6247575` (2023-09-07, archived), MIT | GitHub |
| Evaluation command | `python main.py --mode eval --data_type {detection,structure} --config_file {detection,structure}_config.json --data_root_dir ... --model_load_path ... [--table_words_dir ...]` | README "Evaluation" |
| Weights | `pubtables1m_detection_detr_r18.pth` (115,341,438 B, sha256 `531980d15dc9dbe08a286c454e937aeb44e9d2cfec0abedc8bc64b5344e4d208`) and `pubtables1m_structure_detr_r18.pth` (115,458,190 B, sha256 `8df69515aa7a05ffde803be8066bedcc175f48bde3b91b6e98f5c91311ba39d5`), HF `bsmock/tatr-pubtables1m-v1.0` @ `ecadece25c0addadaa68b50cfff4a87b98b4c602`, MIT. Restored from Drive catalogue `m-tatr` (stream md5 `2b1ce8cf45b32f09c62bda7bd705e044` OK); sha256 equal to the HF pins | `resources/drive_catalog.csv`; E-B5-03 README |
| Data | PubTables-1M test split (HF `bsmock/pubtables-1m` @ `35b1c097`): 57,125 pages + VOC xml (detection), 93,834 table crops + VOC xml + table words (structure). CDLA-Permissive-2.0 | `cards/datasets/pubtables-1m.md` |

## Method notes and deviations

- **Evaluation code unchanged.** `src/main.py`, `src/eval.py`, `src/grits.py`, `src/postprocess.py`,
  `detr/` are used as checked out. Class thresholds 0.5 for every structure class (`src/eval.py`), detection AP over
  all 15 queries, `detection_config.json` / `structure_config.json` unchanged, batch size 2 (data loader batch 4).
  Inputs: detection `MaxResize 800`, structure `RandomMaxResize(1000, 1000)` (`table_datasets.py`, `val`).
- **Two-phase structure run.** In `src/eval.py`, GriTS runs inside the GPU loop. Here the GPU phase stores the
  exact inputs of `eval_tsr_sample` (raw outputs of all 125 queries plus the target), and `score_tsr.py` calls
  the same `eval_tsr_sample` on CPU afterwards, so the GPU is released before the ~2.7 CPU-s per table GriTS
  phase. The smoke test checked that this gives the same numbers as the in-loop run (200 tables: AccCon 0.8350,
  GriTS_Top 0.9873, GriTS_Con 0.9875, GriTS_Loc 0.9822 in both). The TSR summary that `main.py` prints in the
  GPU phase is therefore NaN; the real one is printed by `score_tsr.py`.
- **spawn.** `src/eval.py` forks its GriTS pool after CUDA and DataLoader threads exist; E-B5-03 saw these
  workers deadlock on the DGX. `run_eval.py` sets the `spawn` start method (also used by the DataLoader workers).
- **AdjCon.** `--mode eval` does not compute it; `tatr_hooks` adds `dar_con_original` (blank cells ignored, the
  ICDAR 2013 adjacency metric the paper cites) and `dar_con_new` (with blanks), both from `src/eval.py`.
  The paper's AdjCon is compared with `dar_con_original`.
- **torch.** 2.4.1+cu121 / torchvision 0.19.1 (reused) instead of the pinned 1.13.1 / 0.14.1 of `environment.yml`;
  other versions: numpy 1.26.4, pycocotools 2.0.11, scipy 1.15.3. The checkpoints load with `strict=True`.
- **Subset.** Detection and structure GPU inference cover the full test split (57,125 pages; 93,834 tables, so
  structure-object AP is on all tables). GriTS / AccCon / AdjCon need ~2.7 CPU-s per table on the loaded DGX
  (smoke: 200 tables in 68 s with 8 processes), i.e. ~9 h for 93,834 tables with 8 processes. They are computed
  on a fixed random subset of 20,000 tables (`TSR_SUBSET=20000`, `random.Random(0).sample` over the tables sorted
  by id; ids in `tsr-scored-ids.txt` of the archive). The full set can be scored by leaving `TSR_SUBSET` unset.

## Outputs

Run folders `runs/20261217-experimenter-table-transformer-pubtables-{detection,structure}` (and `-smoke`).
Predictions (`detection-coco-preds.jsonl`, `tsr-inputs-*.pkl`, `structure-part-*.jsonl`, per-table metrics) go to
Drive `experiments/E-B5-01/E-B5-01-outputs.tar.zst` and are deleted locally.
