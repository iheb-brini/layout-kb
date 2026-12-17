# E-B4-02 — reproduce LayoutReader on the ReadingBank test split

Row `E-B4-02` in `resources/experiments.csv` (approved by the owner on 2026-12-17, batch 2; machine DGX, one GPU).

## Question

Do the released LayoutReader weights reproduce the paper's ReadingBank test numbers (Average Page-level BLEU and ARD, Table 2 of Wang et al., EMNLP 2021) when scored with the paper's own metric definitions? The input is the ReadingBank `src` (words in left-to-right, top-to-bottom order, with their boxes). The output is a reordering of those words, compared with the gold `tgt` order.

## Result (run `runs/20261217-experimenter-layoutreader-readingbank`)

| Method | Reported BLEU / ARD | Reproduced on `bert` tokens | Reproduced on `ws` words |
| --- | --- | --- | --- |
| Heuristic (src order) | 0.6972 / 8.46 | 0.7667 / 9.99 | **0.6972 / 8.46** |
| LayoutReader text + layout (official weights) | 0.9819 / 1.75 | **0.9819 / 1.75** | 0.9703 / 1.87 |
| Layout-only port `hantian/layoutreader` (not the paper's model) | 0.9732 / 2.31 (paper's layout-only model) | 0.8519 / 4.32 | 0.8169 / 3.92 |

Both reported rows reproduce exactly, but on different tokenisations: the heuristic on ReadingBank words, the model on the official decode tokens. See the run's `notes.md`, which also flags an inverted reading of the port's output in E-B4-03.

## Quick start (DGX)

```bash
export DATA_ROOT=/home/ihebri/data/layout-kb          # ReadingBank test in $DATA_ROOT/readingbank/raw/data
cd experiments/E-B4-02
ACCEPT_LAYOUTREADER_NC=1 bash setup.sh                # venv, code, weights, sha256 checks, unit tests
LIMIT=200 GPU=4 bash run.sh                           # smoke test -> runs/<date>-...-smoke200
GPU=4 bash run.sh                                     # full run: ~1.4 GPU-h official + 0.4 GPU-h port (+ ~35 min CPU prep)
```

`run.sh` refuses to start if anything other than an idle context below 1 GiB is on the GPU. Options are listed at the top of the script (`BATCH_OFF`, `BATCH_PORT`, `SKIP_OFFICIAL`, `SKIP_PORT`, `PROCS`).

Outputs:
- `runs/<YYYYMMDD>-experimenter-layoutreader-readingbank/`: `config.yaml`, `command.txt`, `env.txt`, `log.txt`, `metrics.json`, `table.md`, `notes.md`, and `per_page_scores.csv` when it is under 10 MB.
- `$DATA_ROOT/_work/E-B4-02/preds/<run>/`: `official.jsonl` (pointer sequences), `port.jsonl` (word orders), `metrics_scored.json` and `per_page_scores.csv`. These files are archived to Drive as `experiments/E-B4-02/E-B4-02-outputs.tar.zst`. They hold word indices and scores only, no ReadingBank text.

## Files

| File | Role |
| --- | --- |
| `setup.sh` | Builds the venv `$DATA_ROOT/_envs/e-b4-02`, reusing torch 2.4.1+cu121 and transformers 4.57.6 of `e-b2-04-doclayout-yolo` through a `.pth` file and adding `nltk==3.9.1` and `pyarrow==17.0.0`. Then it fetches the code and weights at pinned revisions and checks their sha256. |
| `rb_data.py` | Reads the two test parquet files. Page id = global row number. |
| `rb_metrics.py` | Page BLEU (nltk `sentence_bleu`, defaults), ARD, `detokenize`, and the pointer-to-word projection. |
| `decode_official.py` | Official text+layout model. It imports the official `s2s_ft` modules and follows `decode_seq2seq.py` (see its docstring for the differences). |
| `infer_port.py` | Layout-only port `hantian/layoutreader`, run in batches. |
| `score.py` | Scores the heuristic and both models in two tokenisations, with checks. Writes `metrics_scored.json` and per-page scores. |
| `report.py` | Merges the scores with the paper's numbers and runtimes into `metrics.json` and `table.md`. |
| `test_rb_metrics.py` | Unit tests for ARD, BLEU and the helpers. |

## Models

| Model | What it is | Pins | Licence |
| --- | --- | --- | --- |
| **LayoutReader (text + layout), official** | The checkpoint that the official README links ("Our released pre-trained model achieves 98.2% Average Page-level BLEU"). It is a LayoutLM-base seq2seq model (s2s-ft) with a pointer decoder over source word pieces, fine-tuned on ReadingBank train. | HF `zilongwang/layoutreader-base` @ `61c825955d72bb2824c67d906dbda59efee6572c`, `model.safetensors` sha256 `75285cc4b69ffcd2b96a93257621291f292acfb8f79c4329457fc98b26e825aa`, `config.json` sha256 `92098611…c28b`. Code: `microsoft/unilm` @ `31c5b904ca1bf2afb4c234a6675c683a4e5fc7cd` `layoutreader/`. Tokenizer: `google-bert/bert-base-uncased` @ `86b5e093…` `vocab.txt` sha256 `07eced37…a3` | Weights Apache-2.0 (model card). Code MIT (unilm). |
| LayoutReader (layout only), **third-party port** | `hantian/layoutreader`: LayoutLMv3-large token classification, trained by FreeOCR-AI/layoutreader on a *span-level* rebuild of ReadingBank train (words on one line merged; 50 % of pages with shuffled input). One forward pass, then `parse_logits` removes duplicate positions. It is **not** the paper's layout-only model, which was not released. | `hantian/layoutreader` @ `629be376d86fbab624ddc4020804a4e93b5515bc`, sha256 `9df7c046…c53d7d` (full value in `setup.sh`). `helpers.py` @ `3b46ee8`, sha256 `21550570…2053` | CC BY-NC-SA 4.0 (research use, owner-approved for E-B4-03; gate `ACCEPT_LAYOUTREADER_NC=1`) |

The paper's text-only models (BERT, UniLM) and its layout-only LayoutLM model were not released, so they are reported but not reproduced.

## Metrics (copied from the paper, Sec. 5.3, p. 6)

- **Average Page-level BLEU**: "The BLEU score (Papineni et al., 2002) is widely used in sequence generation. … BLEU scores measure the n-gram overlaps between the hypothesis and reference. We report Average Page-level BLEU in our experiments. The page-level BLEU refers to the micro-average precision of n-gram overlaps within a page." The official decode script computes `nltk.translate.bleu_score.sentence_bleu([target], result)` per page (defaults: uniform 1–4-gram weights, no smoothing) and averages the scores over pages. We do the same with nltk 3.9.1.
- **Average Relative Distance (ARD)**: "Given a sequence A = [e1, e2, ..., en] and its generated reordered sequence B = [ei1, ei2, ..., eim], where {i1, ..., im} ⊆ {1, ..., n}, the ARD score is calculated as follows: s(ek, B) = |k − I(ek, B)| if ek ∈ B, n otherwise; ARD(A, B) = 1/n Σ_{ek∈A} s(ek, B), where ek is the k-th element in sequence A; I(ek, B) is the index of ek in B; n is the length of sequence A." The paper does not say how repeated elements are matched. We match the j-th occurrence of a word in A with its j-th occurrence in B. This is the only variant we tried that gives the paper's heuristic ARD: 8.457 against 8.46 reported. Matching by word position gives 9.68, and matching every repeat to its first occurrence gives 35.44 (notes.md). Like BLEU, ARD is averaged over pages.
- **Tokenisation.** The paper does not state it. Two token sets are used:
  - `ws`: ReadingBank words split on whitespace. ReadingBank's own `bleu` column, whose mean (0.6972) is the paper's heuristic BLEU, equals `sentence_bleu` on these words for every one of the 50,009 pages (max |diff| 1e-16). The heuristic ARD of 8.46 also comes out on these words.
  - `bert`: the official decode output. Words go through BertTokenizer (uncased) into word pieces, references are cut to 511 pieces, and the pieces are glued back with `detokenize`. This lowercases words and splits off punctuation. The released model's "98.2" (README; comment in `decode_seq2seq.py`) is computed this way.
  - For the official model in `ws`, each word is placed where the pointer first hits any of its pieces, and words never pointed to are omitted.
  - For word-order methods in `bert`, the predicted word order is word-pieced the same way.

## Sources

- Paper: https://arxiv.org/abs/2108.11591v2 (PDF v2, 27 Aug 2021). Table 2 (p. 6, reading order detection), Table 3 and Table 4 (p. 7, input-order study), Tables 5 and 6 (p. 7, text-line adaptation to OCR engines; not reproduced, because the OCR text lines are not public), Sec. 5.3 (metrics), Table 1 (p. 4, dataset statistics). Read 2026-12-17.
- Official code and README: https://github.com/microsoft/unilm/tree/31c5b904ca1bf2afb4c234a6675c683a4e5fc7cd/layoutreader (`README.md` "Run", step 4 decoding command; `decode_seq2seq.py`; `s2s_ft/modeling_decoding.py`, `s2s_loader.py`, `utils.py`). Read 2026-12-17.
- Weights: https://huggingface.co/zilongwang/layoutreader-base/tree/61c825955d72bb2824c67d906dbda59efee6572c. The model card says `main` now holds the complete original checkpoint, restored on 2026-09-21. The earlier upload, still at tag `v1-old`, was missing the layout embeddings and the pointer head.
- Port: https://huggingface.co/hantian/layoutreader/tree/629be376d86fbab624ddc4020804a4e93b5515bc and https://github.com/FreeOCR-AI/layoutreader/tree/3b46ee82cd02dcea94ee4064152e5f4de91e205e (`README.md`, `tools.py`, `v3/helpers.py`).
- Data: `cards/datasets/readingbank.md`, HF `zilongwang/ReadingBank` @ `dc9308f0…`. Research use only, do not redistribute, so no ReadingBank text goes into this repository or into the archive.

## Deviations from the official set-up

1. **apex LayerNorm.** The official install builds NVIDIA apex, and `modeling_decoding.py` then uses apex `FusedLayerNorm`. Without apex, the file's fallback LayerNorm computes `(x-u).pow(2)` in fp16 and overflows. With `--fp16` that gave a BLEU (bert) of 0.866 instead of about 0.98 on the 200-page smoke test. `decode_official.py` registers `torch.nn.LayerNorm` as apex's `FusedLayerNorm`; it keeps fp32 statistics, as apex does. On 64 pages, fp16 with this shim gave pointer sequences identical to an fp32 run.
2. Modern `transformers` 4.57 `BertTokenizer` replaces 2.10, with the same vocabulary and `do_lower_case`.
3. Weights are read from `model.safetensors`. The missing pooler and next-sentence head are not used by decoding.
4. All 50,009 pages are decoded. The official loop drops the last partial batch of 32, which is the 25 shortest pages. `metrics.json` also gives the score on the official 49,984-page subset.
5. **Batch size and stopping.** The batch size is 128 instead of 32. Each batch stops decoding after its longest reference instead of always running 511 steps. Greedy decoding is causal and the official script cuts the output to the reference length, so stopping early is exact: on the 200 smoke pages, at the same batch size, all pointers were identical. The batch size itself is not neutral in fp16: batch 128 against 256 changed the pointers of 2 of the 200 pages (notes.md).
