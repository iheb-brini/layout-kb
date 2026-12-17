#!/usr/bin/env python3
"""Fetch selected members of a zip stored on Drive by range reads, without downloading the zip.

    python3 fetch_zip.py --listing <contents.txt> --drive-path experiments/E-B7-04/<zip> --dest DIR PATTERN...

The listing is the per-archive file listing in $DATA_ROOT/_archives/contents/ (tab-separated:
size, name, local-header offset, compressed size, method, crc32), made by scripts/drive_catalog.py.
Members whose byte ranges lie close together are fetched in one `rclone cat --offset --count` call
(gap <= --gap bytes), then split, inflated and CRC-checked here. Same idea as
scripts/drive_catalog.py fetch_zip_members, with coalescing so that hundreds of members do not need
hundreds of round trips.
"""
import argparse
import fnmatch
import struct
import subprocess
import sys
import zlib
from pathlib import Path

RC = ["rclone", "--drive-root-folder-id", "1m1zdWdA8FZT_UfmqJBpGPvaUM-2_50SO", "--tpslimit", "2"]


def read_listing(path):
    idx = {}
    for line in Path(path).read_text(errors="replace").splitlines():
        p = line.split("\t")
        if len(p) >= 6 and not p[1].endswith("/"):
            idx[p[1]] = (int(p[0]), int(p[2]), int(p[3]), int(p[4]), p[5])
    return idx


def rng(drive_path, off, n):
    r = subprocess.run(RC + ["cat", "--offset", str(off), "--count", str(n), f"gdrive:{drive_path}"],
                       capture_output=True, check=True)
    if len(r.stdout) != n:
        raise RuntimeError(f"short read at {off}: {len(r.stdout)} of {n}")
    return r.stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--listing", required=True)
    ap.add_argument("--drive-path", required=True)
    ap.add_argument("--dest", required=True)
    ap.add_argument("--gap", type=int, default=2_000_000)
    ap.add_argument("--max-span", type=int, default=400_000_000)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("patterns", nargs="+")
    a = ap.parse_args()
    idx = read_listing(a.listing)
    names = sorted((n for n in idx if any(fnmatch.fnmatch(n, p) for p in a.patterns)), key=lambda n: idx[n][1])
    dest = Path(a.dest)
    names = [n for n in names if not (dest / n).is_file() or (dest / n).stat().st_size != idx[n][0]]
    if not names:
        print("nothing to fetch")
        return
    # groups of members; 1 KB slack per member for the local header (30 + name + extra field)
    groups, cur = [], []
    for n in names:
        lho, csize = idx[n][1], idx[n][2]
        if cur:
            start = idx[cur[0]][1]
            end = idx[cur[-1]][1] + idx[cur[-1]][2] + 1024
            if lho - end <= a.gap and lho + csize + 1024 - start <= a.max_span:
                cur.append(n)
                continue
            groups.append(cur)
        cur = [n]
    groups.append(cur)
    total = sum(idx[g[-1]][1] + idx[g[-1]][2] + 1024 - idx[g[0]][1] for g in groups)
    print(f"{len(names)} members in {len(groups)} range reads, {total / 1e6:.1f} MB transferred", flush=True)
    if a.dry_run:
        return
    for gi, g in enumerate(groups):
        start = idx[g[0]][1]
        end = idx[g[-1]][1] + idx[g[-1]][2] + 1024
        buf = rng(a.drive_path, start, end - start)
        for n in g:
            size, lho, csize, method, crc = idx[n]
            o = lho - start
            if buf[o:o + 4] != b"PK\x03\x04":
                sys.exit(f"no local header for {n}")
            nlen, elen = struct.unpack("<HH", buf[o + 26:o + 30])
            s = o + 30 + nlen + elen
            raw = buf[s:s + csize]
            if len(raw) != csize:   # extra field longer than the slack: read the member alone
                raw = rng(a.drive_path, lho + 30 + nlen + elen, csize)
            data = raw if method == 0 else zlib.decompressobj(-15).decompress(raw)
            if f"{zlib.crc32(data) & 0xffffffff:08x}" != crc or len(data) != size:
                sys.exit(f"crc/size mismatch for {n}")
            out = dest / n
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(data)
        print(f"  group {gi + 1}/{len(groups)}: {len(g)} members ok", flush=True)


if __name__ == "__main__":
    main()
