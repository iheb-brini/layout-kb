"""ReadingBank test pages from the HF parquet release (zilongwang/ReadingBank @ dc9308f0).

Page ids are the global row number over test-00000 then test-00001 (0..50008).
Columns used: src (words, left-to-right/top-to-bottom), tgt (gold order), tgt_index (gold permutation:
tgt word k = src word tgt_index[k]), src_layout (one [x0, y0, x1, y1] box per src word, 0-1000), bleu.
"""
import os

FILES = ["test-00000-of-00002.parquet", "test-00001-of-00002.parquet"]
COLUMNS = ["src", "tgt", "tgt_index", "src_layout", "bleu"]


def load_pages(data_dir, limit=0, columns=COLUMNS):
    import pyarrow.parquet as pq
    rows = []
    for f in FILES:
        rows += pq.read_table(os.path.join(data_dir, f), columns=columns).to_pylist()
        if limit and len(rows) >= limit:
            break
    if limit:
        rows = rows[:limit]
    for i, r in enumerate(rows):
        r["page_id"] = i
    return rows
