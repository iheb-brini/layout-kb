#!/usr/bin/env python3
"""Restore only chosen folders of the Drive copy of cBAD 2017 without downloading the whole zip.

The Drive file datasets/cbad-2017/cbad-2017.zip (7.5 GB, catalogue id ds-cbad-2017) is a zip of an
earlier $DATA_ROOT/cbad-2017 folder: raw/ (the extracted Zenodo v4 zip, all four splits) plus E-B3-02's
kraken predictions in work/. Its central-directory listing is kept in
$DATA_ROOT/_archives/contents/datasets__cbad-2017__cbad-2017.zip.txt (tab-separated: size, path,
local-header offset, compressed size, method, crc32).

The listing shows that each split folder is one contiguous byte range of the zip. This script reads
one such range from stdin (`rclone cat --offset A --count N`), walks the local file headers in it,
inflates each member, checks its CRC-32 and size against the listing and writes the members whose
path starts with one of --keep. Nothing is stored compressed, so disk use is the extracted size.

usage: rclone cat --offset A --count N gdrive:... | python3 fetch_cbad.py --listing L --start A --dest D --keep PREFIX...
"""
import argparse
import struct
import sys
import zlib
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--listing", required=True)
    ap.add_argument("--start", type=int, required=True, help="absolute zip offset of the first byte on stdin")
    ap.add_argument("--dest", required=True, help="folder that receives the paths after --strip")
    ap.add_argument("--strip", default="cbad-2017/", help="prefix removed from member paths")
    ap.add_argument("--keep", nargs="+", required=True, help="member path prefixes to write")
    a = ap.parse_args()

    entries = {}
    for line in open(a.listing, encoding="utf-8"):
        size, path, off, csize, method, crc = line.rstrip("\n").split("\t")
        entries[int(off)] = (path, int(size), int(csize), int(method), int(crc, 16))
    offsets = sorted(entries)

    src = sys.stdin.buffer
    pos = a.start
    dest = Path(a.dest)
    written = skipped = 0
    nbytes = 0

    def read_exact(n):
        nonlocal pos
        chunks, left = [], n
        while left:
            b = src.read(min(left, 1 << 22))
            if not b:
                raise EOFError(f"stream ended at zip offset {pos}, {left} bytes short")
            chunks.append(b)
            left -= len(b)
        pos += n
        return b"".join(chunks)

    import bisect
    i = bisect.bisect_left(offsets, a.start)
    while i < len(offsets):
        off = offsets[i]
        if off < pos:
            i += 1
            continue
        if off > pos:  # data descriptor or padding between members
            try:
                read_exact(off - pos)
            except EOFError:
                break
        path, size, csize, method, crc = entries[off]
        try:
            hdr = read_exact(30)
        except EOFError:
            break
        sig, _ver, _flag, meth, _t, _d, _crc, _cs, _us, nlen, xlen = struct.unpack("<IHHHHHIIIHH", hdr)
        if sig != 0x04034B50:
            sys.exit(f"bad local header signature at {off}")
        name = read_exact(nlen).decode("utf-8")
        read_exact(xlen)
        if name != path:
            sys.exit(f"listing/zip mismatch at {off}: {name!r} vs {path!r}")
        try:
            data = read_exact(csize)
        except EOFError:
            print(f"stream ended inside {path}; stopping", file=sys.stderr)
            break
        i += 1
        if path.endswith("/") or not any(path.startswith(k) for k in a.keep):
            skipped += 1
            continue
        if meth == 8:
            data = zlib.decompress(data, -15)
        elif meth != 0:
            sys.exit(f"unsupported compression {meth} for {path}")
        if len(data) != size or (zlib.crc32(data) & 0xFFFFFFFF) != crc:
            sys.exit(f"size/CRC mismatch for {path}")
        rel = path[len(a.strip):] if path.startswith(a.strip) else path
        out = dest / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)
        written += 1
        nbytes += size
        if written % 200 == 0:
            print(f"{written} files, {nbytes / 1e9:.2f} GB", file=sys.stderr, flush=True)
    print(f"done: wrote {written} files ({nbytes / 1e9:.2f} GB), skipped {skipped}, stopped at zip offset {pos}")


if __name__ == "__main__":
    main()
