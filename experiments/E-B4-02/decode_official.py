#!/usr/bin/env python3
"""Official LayoutReader (text + layout) on the ReadingBank test split.

Model: zilongwang/layoutreader-base @ 61c82595 (linked from the official README,
microsoft/unilm@31c5b90:layoutreader/README.md, step 2). Code: the official s2s_ft package of that
commit (fetched by setup.sh, not copied into the repository), imported from --code-dir.

This script follows microsoft/unilm@31c5b90:layoutreader/decode_seq2seq.py with the README's decoding
command (--fp16 --model_type layoutlm --tokenizer_name bert-base-uncased --do_lower_case
--max_seq_length 1024 --max_tgt_length 511 --batch_size 32 --beam_size 1 --length_penalty 0
--forbid_duplicate_ngrams --mode s2s --forbid_ignore_word "."). Differences, all in the plumbing:
  * input pages come from the parquet release instead of the old *text*.json / *layout*.json files;
    the word-piece / box features are built exactly as load_and_cache_layoutlm_examples does it
    (its two nested functions are re-typed below because they cannot be imported);
  * transformers 4.57 BertTokenizer (slow, same vocab, do_lower_case) instead of transformers 2.10;
  * weights are read from model.safetensors (same tensors as pytorch_model.bin, per the model card);
  * every page is decoded: the official loop `while first_batch or (next_i + bs <= n)` skips the
    last partial batch (the 25 shortest pages when bs=32); score.py recomputes that subset (the
    `official_skip` field written here is only filled when --batch-size is 32);
  * the pointer sequences are saved (JSONL) and scored by score.py instead of inline;
  * by default a batch stops decoding after its longest reference (--no-trim-steps for all 511 steps);
    kept pointers are unchanged (200 of 200 smoke pages identical at the same batch size, notes.md).
    The batch size itself is not neutral in fp16: batch 128 vs 256 changed the pointers of 2 of 200 pages.
"""
import argparse
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rb_data  # noqa: E402
from rb_metrics import valid_box  # noqa: E402

MAX_SEQ_LENGTH = 1024
MAX_TGT_LENGTH = 511
MAX_SRC_LENGTH = MAX_SEQ_LENGTH - 2 - MAX_TGT_LENGTH   # 511, as in decode_seq2seq.py


def build_features(page, tok):
    """load_and_cache_layoutlm_examples (s2s_ft/utils.py), layout_flag=True, no shuffling."""
    words = page["src"].split()
    layout = page["src_layout"]
    src, wp_word, index_split = [], [], {}
    new_token_index = 1
    for i, (word, box) in enumerate(zip(words, layout)):
        if not valid_box(box):
            continue
        ids = tok.convert_tokens_to_ids(tok.tokenize(word))
        index_split[i] = []
        for t in ids:
            src.append([t] + list(box))
            wp_word.append(i)
            index_split[i].append(new_token_index)
            new_token_index += 1
    tgt_ids, tgt_index = [], []
    tgt_words = page["tgt"].split()
    for word, i in zip(tgt_words, page["tgt_index"]):
        box = layout[i]                       # tgt_layout[k] == src_layout[tgt_index[k]]
        if not valid_box(box):
            continue
        ids = tok.convert_tokens_to_ids(tok.tokenize(word))
        for t, ii in zip(ids, index_split[i]):
            tgt_ids.append(t)
            tgt_index.append(min(ii, 1024 - 1))
    return src, wp_word, tgt_ids


def install_apex_layernorm_shim():
    """The official set-up installs NVIDIA apex, and modeling_decoding.py then uses apex FusedLayerNorm,
    which normalises half-precision inputs with fp32 statistics. Without apex the file falls back to a
    hand-written LayerNorm whose (x - u).pow(2) runs in fp16 and overflows (|x - u| > 256): with --fp16
    that gave Avg. BLEU 0.87 instead of 0.98 on the 200-page smoke test (notes.md). torch.nn.LayerNorm
    has the same signature for this use and also keeps fp32 statistics on CUDA, so it stands in for apex."""
    import types
    import torch
    mod = types.ModuleType("apex.normalization.fused_layer_norm")
    mod.FusedLayerNorm = torch.nn.LayerNorm
    norm = types.ModuleType("apex.normalization")
    norm.fused_layer_norm = mod
    apex = types.ModuleType("apex")
    apex.normalization = norm
    sys.modules.update({"apex": apex, "apex.normalization": norm, "apex.normalization.fused_layer_norm": mod})


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data-dir", required=True)
    p.add_argument("--code-dir", required=True, help="official layoutreader/ folder (holds s2s_ft/)")
    p.add_argument("--model-dir", required=True)
    p.add_argument("--tokenizer-dir", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--limit", type=int, default=0)
    p.add_argument("--batch-size", type=int, default=32)
    p.add_argument("--fp16", action="store_true")
    p.add_argument("--threads", type=int, default=8)
    p.add_argument("--no-trim-steps", dest="trim_steps", action="store_false",
                   help="decode all 511 steps for every batch, as the official script does")
    p.add_argument("--layernorm", default="apex-shim", choices=["apex-shim", "fallback"],
                   help="apex-shim: torch.nn.LayerNorm in place of apex FusedLayerNorm (default); "
                        "fallback: the file's own fp16-unsafe LayerNorm")
    a = p.parse_args()

    import torch
    from safetensors.torch import load_file
    from transformers import BertTokenizer
    torch.set_num_threads(a.threads)
    if a.layernorm == "apex-shim":
        install_apex_layernorm_shim()
    sys.path.insert(0, a.code_dir)
    import s2s_ft.s2s_loader as seq2seq_loader
    from s2s_ft.modeling_decoding import LayoutlmForSeq2SeqDecoder, BertConfig
    from s2s_ft.utils import convert_src_layout_inputs_to_tokens, convert_tgt_layout_inputs_to_tokens

    torch.manual_seed(123)
    tok = BertTokenizer.from_pretrained(a.tokenizer_dir, do_lower_case=True)
    vocab = tok.vocab
    config = BertConfig.from_json_file(os.path.join(a.model_dir, "config.json"), layoutlm_only_layout_flag=False)
    proc = seq2seq_loader.Preprocess4Seq2seqDecoder(
        list(vocab.keys()), tok.convert_tokens_to_ids, MAX_SEQ_LENGTH, max_tgt_length=MAX_TGT_LENGTH,
        pos_shift=False, source_type_id=config.source_type_id, target_type_id=config.target_type_id,
        cls_token=tok.cls_token, sep_token=tok.sep_token, pad_token=tok.pad_token, layout_flag=True)
    mask_word_id, eos_word_ids, sos_word_id = tok.convert_tokens_to_ids([tok.mask_token, tok.sep_token, tok.sep_token])
    forbid_ignore_set = set(tok.convert_tokens_to_ids(["."]))
    sd = load_file(os.path.join(a.model_dir, "model.safetensors"))
    model = LayoutlmForSeq2SeqDecoder.from_pretrained(
        a.model_dir, config=config, state_dict=sd, mask_word_id=mask_word_id, search_beam_size=1,
        length_penalty=0, eos_id=eos_word_ids, sos_id=sos_word_id, forbid_duplicate_ngrams=True,
        forbid_ignore_set=forbid_ignore_set, ngram_size=3, min_len=1, mode="s2s",
        max_position_embeddings=MAX_SEQ_LENGTH, pos_shift=False)
    # The pooler and the next-sentence head are built but never used by greedy decoding
    # (self.cls(last_hidden, None, ...) -> no pooled output); the released checkpoint does not hold them.
    unused = {"bert.pooler.dense.weight", "bert.pooler.dense.bias",
              "cls.seq_relationship.weight", "cls.seq_relationship.bias"}
    missing = [k for k in model.missing_keys if k not in unused]
    print("missing keys (unused heads ignored):", missing, flush=True)
    if missing:
        raise SystemExit("weights do not cover the model; refusing to decode")
    if a.fp16:
        model.half()
    dev = torch.device("cuda")
    model.to(dev).eval()

    t0 = time.time()
    pages = rb_data.load_pages(a.data_dir, a.limit)
    feats = []
    for pg in pages:
        src, wp_word, tgt_ids = build_features(pg, tok)
        feats.append({"source_ids": src, "target_ids": [[t, 0, 0, 0, 0] for t in tgt_ids], "wp_word": wp_word})
    input_lines = convert_src_layout_inputs_to_tokens(feats, tok.convert_ids_to_tokens, MAX_SRC_LENGTH, layout_flag=True)
    target_lines = convert_tgt_layout_inputs_to_tokens(feats, tok.convert_ids_to_tokens, MAX_TGT_LENGTH, layout_flag=True)
    n_trunc_src = sum(len(f["source_ids"]) > MAX_SRC_LENGTH for f in feats)
    n_trunc_tgt = sum(len(f["target_ids"]) > MAX_TGT_LENGTH for f in feats)
    print(f"{len(pages)} pages prepared in {time.time() - t0:.1f} s; source > {MAX_SRC_LENGTH} pieces: "
          f"{n_trunc_src}; target > {MAX_TGT_LENGTH} pieces: {n_trunc_tgt}", flush=True)

    order = sorted(range(len(input_lines)), key=lambda k: -len(input_lines[k]))  # as the official script
    n = len(order)
    official_kept = (n // a.batch_size) * a.batch_size if n >= a.batch_size else n
    skip_ids = set(order[official_kept:]) if a.batch_size == 32 else set()
    nb = math.ceil(n / a.batch_size)
    t1 = time.time()
    with open(a.out, "w", encoding="utf-8") as fo, torch.no_grad():
        for b in range(nb):
            chunk = order[b * a.batch_size:(b + 1) * a.batch_size]
            buf = [input_lines[k] for k in chunk]
            max_a_len = max(len(x) for x in buf)
            instances = [proc((x, max_a_len)) for x in buf]
            batch = seq2seq_loader.batch_list_to_batch_tensors(instances)
            batch = [t.to(dev) if t is not None else None for t in batch]
            input_ids, token_type_ids, position_ids, input_mask, mask_qkv, task_idx = batch
            if a.trim_steps:
                # Greedy decoding is causal: step t only reads positions <= t of these tensors, and
                # outputs past the reference length are cut anyway (decode_seq2seq.py keeps
                # output_tokens[:len(target)]). Stopping after the batch's longest reference therefore
                # leaves every kept pointer unchanged and skips the rest of the 511 steps.
                cut = (MAX_SRC_LENGTH + 2) + max(1, max(len(target_lines[k]) for k in chunk))
                token_type_ids, position_ids = token_type_ids[:, :cut], position_ids[:, :cut]
                input_mask = input_mask[:, :cut, :cut]
            out = model(input_ids, token_type_ids, position_ids, input_mask, task_idx=task_idx, mask_qkv=mask_qkv)
            out = out.tolist()
            for k, ptr in zip(chunk, out):
                n_tgt = len(target_lines[k])
                fo.write(json.dumps({"page_id": pages[k]["page_id"], "n_src_wp": len(input_lines[k]),
                                     "n_tgt_wp": n_tgt, "ptr": ptr[:n_tgt],
                                     "official_skip": k in skip_ids}) + "\n")
            if (b + 1) % 20 == 0 or b == nb - 1:
                el = time.time() - t1
                done = min((b + 1) * a.batch_size, n)
                print(f"batch {b + 1}/{nb}: {done} pages, {el:.0f} s, {el / done:.4f} s/page, "
                      f"eta {el / done * (n - done) / 60:.1f} min, peak mem "
                      f"{torch.cuda.max_memory_allocated() / 2**30:.2f} GiB", flush=True)
    print(f"official decode done: {n} pages in {time.time() - t1:.1f} s -> {a.out}", flush=True)


if __name__ == "__main__":
    main()
