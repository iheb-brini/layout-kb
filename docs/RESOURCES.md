# Layout-KB — Resources

**Owner:** Iheb · **Written:** 2026-11-28 · **Tables:** `resources/*.csv` (this file explains them)

Agents propose experiments. The owner decides where each one runs and prepares the environment. No run above tier T0 starts until its row in `resources/experiments.csv` says `approved` and names a machine.

---

## 1. Compute tiers

| Tier | Machine | Use for |
| --- | --- | --- |
| T0 | Local workstation | Classical methods, PDF parsing, dataset conversion, metric checks. No GPU. |
| T1 | Remote GPU server | Inference with released weights, probe-set runs, small fine-tunes. |
| T2 | A100 server | Training runs, VLM parsers, large comparisons. |
| T3 | University cluster | Multi-run sweeps that exceed one A100. |
| T4 | Rented GPU | Quick inference or tests when T1 and T2 are busy. Probe set and small test splits only, because data must be uploaded each time. |

`resources/machines.csv` holds one row per tier. Most hardware fields are empty: **fill in GPU model, VRAM, RAM and free disk for T0, T1 and T3**, and the scheduler limits for T3. Agents read this file to check that an experiment fits before proposing a tier.

**GPU classes** used in the experiment table (planning estimates, not measurements):

| Class | GPU-hours per experiment | Handover budget consequence |
| --- | --- | --- |
| none | 0 | — |
| S | under 1 | — |
| M | 1 to 6 | Within the per-run limit |
| L | 6 to 40 | A single run may pass 6 hours: needs explicit approval (handover section 9) |
| XL | over 40 | Exceeds the 40 GPU-hour block budget on one GPU: cluster, or cut the grid |

## 2. Proposed experiments

`resources/experiments.csv` lists 26 experiments. Each has a question, the data it needs, an environment, a tier and a GPU class.

| Tier and class | Experiments | Which |
| --- | ---: | --- |
| T0, no GPU | 10 | All of B0; dataset audits and metric checks in B1, B4, B5; classical line segmentation in B3 |
| T1, class S | 5 | Probe-set runs of published detectors, Kraken, LayoutReader, zero-shot transfer, attribution maps |
| T1, class M | 4 | Reproducing reported results from released weights (DocLayNet, cBAD, PubTables-1M), metric ranking check |
| T2, class M | 3 | Same-protocol comparison on three datasets; VLM parsers; grounding prompts |
| T2, class L | 2 | Fine-tuning two detectors on DocLayNet; engineering-drawing baseline |
| T3, class XL | 2 | Degradation sweep; training under injected label noise |

By phase: 3 in Phase 0, 8 in Phase 1, 8 in Phase 2, 4 in Phase 3, 3 in Phase 4.

What this means for you:

- **Phase 0 needs no GPU.** Everything runs locally once the `classical` environment and the probe set exist.
- **Phase 1 is the first GPU use**: T1 for inference in January–February, the A100 for two fine-tuning runs.
- **The cluster is only needed in Phase 4**, for the two B8 sweeps.
- **Rental is optional throughout.** It suits E-B2-01 and single-parser tests in E-B6-01.

### Status values

| Status | Meaning | Set by |
| --- | --- | --- |
| `proposed` | Suggested; nothing may run | Agents (through `resources/inbox/`), or this first list |
| `approved` | May run on the machine named in `machine` | Owner |
| `running`, `done` | A run folder exists in `runs/` | Experimenter or code agent |
| `dropped` | Will not run; reason in `notes` | Owner |

An approved experiment becomes one or more leads (`check_code`, `reproduce_result`, `compare`) with `params.experiment` set to its id. Each run records the experiment id, tier and machine in `config.yaml`.

## 3. Environments

`resources/environments.csv` lists 9 environments. One is ready (`kb-tools`); 8 are proposed.

| Environment | Needed from | Tier |
| --- | --- | --- |
| `kb-tools` | Phase 0 (ready) | T0 |
| `classical` | Phase 0 | T0 |
| `omnidocbench` | Phase 1 | T0 |
| `detect-ultralytics`, `detect-transformers`, `detect-detectron2` | Phase 1 | T1, T2, T4 |
| `kraken` | Phase 2 | T1 |
| one `vlm-parser` environment per parser, `ollama` | Phase 3 | T2, T4 |

Rules:

- No Docker. One venv or conda environment per row, under `$DATA_ROOT/_envs/<env>` on the machine that runs it.
- Package lists in the table are starting points. The code agent pins exact versions at install time and records them in the run's `env.txt` and in the code card.
- A repository that cannot share an environment gets its own, named `<env>-<repo>`.
- System packages (NVIDIA driver, CUDA runtime, build toolchain, tesseract, ollama) are installed by the owner. Set `status` to `ready` and fill in `machine` when an environment works.

## 4. Storage

`resources/storage.csv` has one row per dataset and per working area. The `basis` column says how far to trust each figure.

| Basis | Meaning |
| --- | --- |
| `measured` | Read from the Zenodo or Hugging Face API on the date in `checked` |
| `estimate` | Unverified figure from memory, for planning only |
| `unknown` | Not checked yet |

| What | GB | Basis |
| --- | ---: | --- |
| Datasets, measured (9) | 160 | measured |
| Datasets, estimated (PubLayNet, DocBank, DocLayNet) | 180 | estimate |
| Datasets, unknown (M6Doc, D4LA, PRImA, cBAD 2019, ReadingBank, PubTabNet, FinTabNet) | ? | unknown |
| Environments, weights, repositories, runs, caches | 274 | estimate |

**Planning figure:** about 500 GB for datasets on the machine that holds `DATA_ROOT`, and about 250 GB for environments and weights on each GPU machine that runs them. The dataset agent replaces every estimate with a measured size before downloading.

Points that need a decision:

- **B1 is close to its 200 GB block limit** before M6Doc and D4LA are counted (about 182 GB, mostly estimated).
- **Two or three datasets pass the 50 GB per-dataset limit:** PubTables-1M (117 GB, measured), PubLayNet and DocBank (estimated). Each needs your approval before download.
- **Converted copies should not duplicate images.** The COCO and PAGE-XML copies hold annotations and link to the raw images. Without this, storage roughly doubles.
- **Datasets do not need to be on every machine.** T1 and T2 need the test splits they evaluate on; only training runs need a full training split.

## 5. What to prepare, by phase

| Phase | Machines | Environments | Storage to free |
| --- | --- | --- | --- |
| 0 (Dec 2026) | T0 | `classical` | Under 5 GB |
| 1 (Jan–Mar 2027) | T0, T1, T2 | `omnidocbench`, the three `detect-*` | About 200 GB of datasets; about 100 GB on T1 and T2 for environments and weights |
| 2 (Apr–Jun 2027) | T0, T1 | `kraken` | About 150 GB more (PubTables-1M dominates) |
| 3 (Jul–Sep 2027) | T2, optionally T4 | `vlm-parser` environments, `ollama` | Datasets are small; weights for VLMs dominate |
| 4 (Oct–Nov 2027) | T1, T3 | reuse | Perturbed copies of test subsets |

## 6. How an agent proposes an experiment

1. Write one row, with the columns of `resources/experiments.csv`, to `resources/inbox/<lead-id>.csv`, with `status: proposed`.
2. The curator merges it into `resources/experiments.csv` at the next `curate` run.
3. The owner sets `approved` and `machine`, or `dropped`.
4. If a run turns out to need more than its tier offers, stop, set the lead `blocked`, and say what is needed (handover section 11).
