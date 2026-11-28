#!/usr/bin/env python3
"""Helpers for the DocLayNet core archive, used by get_doclaynet.sh.

Standard library only. Run with `python3 -I`.

Sub-commands
  plan    URL SPLITS            print the bytes a subset download needs (from the
                                archive's central directory, read with HTTP range requests)
  extract URL SPLITS OUT [-j N] extract COCO/*.json and the PNGs of SPLITS into OUT,
                                using HTTP range requests (no full 30 GB download).
                                Every member is CRC-checked. Existing files of the
                                right size are skipped, so re-runs resume.
  verify  OUT SPLITS            check that COCO/<split>.json exists, has the expected
                                image count, and that every referenced PNG exists.

SPLITS is a comma list of train,val,test.

The range approach relies on the server honouring `Range:` (the IBM COS bucket
answered 206 to range requests when this was written on 2026-11-28).
"""
import argparse
import concurrent.futures as cf
import io
import json
import os
import struct
import sys
import time
import urllib.request
import zipfile
import zlib

# Image counts per split, measured on 2026-11-28 by reading COCO/{train,val,test}.json
# from DocLayNet_core.zip (v1.0.0). They agree with the per-split counts that the
# DS4SD/DocLayNet README shows for the Hugging Face loader (69,375 / 6,489 / 4,999).
EXPECTED_IMAGES = {"train": 69375, "val": 6489, "test": 4999}
UA = {"User-Agent": "layout-kb-downloader"}


class RangeFile(io.RawIOBase):
    """Seekable read-only file over HTTP range requests."""

    def __init__(self, url):
        self.url = url
        self.pos = 0
        req = urllib.request.Request(url, method="HEAD", headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r:
            self.size = int(r.headers["Content-Length"])

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, whence=0):
        if whence == 0:
            self.pos = off
        elif whence == 1:
            self.pos += off
        else:
            self.pos = self.size + off
        return self.pos

    def readinto(self, b):
        if self.pos >= self.size:
            return 0
        end = min(self.pos + len(b), self.size) - 1
        data = get_range(self.url, self.pos, end)
        b[: len(data)] = data
        self.pos += len(data)
        return len(data)


def get_range(url, start, end, tries=5):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={**UA, "Range": f"bytes={start}-{end}"})
            with urllib.request.urlopen(req, timeout=120) as r:
                if r.status != 206:
                    raise IOError(f"server answered {r.status} to a range request; range mode unusable")
                return r.read()
        except Exception as e:  # network hiccup: back off and retry
            last = e
            time.sleep(2 ** i)
    raise IOError(f"range {start}-{end} failed after {tries} tries: {last}")


def open_zip(url):
    return zipfile.ZipFile(io.BufferedReader(RangeFile(url), buffer_size=1 << 20))


def split_list(s):
    out = [x.strip() for x in s.split(",") if x.strip()]
    bad = [x for x in out if x not in EXPECTED_IMAGES]
    if bad or not out:
        sys.exit(f"bad SPLITS {s!r}; use a comma list of train,val,test")
    return out


def members_for(z, splits):
    infos = {i.filename: i for i in z.infolist()}
    want = [infos[f"COCO/{s}.json"] for s in ("train", "val", "test")]  # all annotations: small
    for s in splits:
        coco = json.loads(z.read(f"COCO/{s}.json"))
        for im in coco["images"]:
            name = "PNG/" + im["file_name"]
            if name not in infos:
                sys.exit(f"{name} referenced by COCO/{s}.json is not in the archive")
            want.append(infos[name])
    seen, uniq = set(), []
    for i in want:
        if i.filename not in seen:
            seen.add(i.filename)
            uniq.append(i)
    return uniq


def cmd_plan(a):
    z = open_zip(a.url)
    ms = members_for(z, split_list(a.splits))
    print(json.dumps({
        "members": len(ms),
        "download_bytes": sum(m.compress_size for m in ms),
        "disk_bytes": sum(m.file_size for m in ms),
    }))


def fetch_member(url, m, out):
    if m.is_dir():
        return 0
    dest = os.path.join(out, m.filename)
    if os.path.exists(dest) and os.path.getsize(dest) == m.file_size:
        return 0
    # local header is 30 bytes + name + extra; extra length is only known from the
    # local header itself, so over-read by 4 KiB, parse, and re-fetch if that was short.
    slack = 4096
    raw = get_range(url, m.header_offset, m.header_offset + 30 + len(m.filename.encode()) + slack + m.compress_size)
    sig, = struct.unpack("<I", raw[:4])
    if sig != 0x04034B50:
        raise IOError(f"bad local header for {m.filename}")
    n, e = struct.unpack("<HH", raw[26:30])
    if 30 + n + e + m.compress_size > len(raw):
        raw = get_range(url, m.header_offset, m.header_offset + 30 + n + e + m.compress_size - 1)
    data = raw[30 + n + e: 30 + n + e + m.compress_size]
    if len(data) != m.compress_size:
        raise IOError(f"short read for {m.filename}")
    if m.compress_type == zipfile.ZIP_STORED:
        content = data
    elif m.compress_type == zipfile.ZIP_DEFLATED:
        content = zlib.decompressobj(-15).decompress(data)
    else:
        raise IOError(f"unsupported compression {m.compress_type} for {m.filename}")
    if zlib.crc32(content) & 0xFFFFFFFF != m.CRC or len(content) != m.file_size:
        raise IOError(f"CRC/size mismatch for {m.filename}")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    tmp = dest + ".part"
    with open(tmp, "wb") as f:
        f.write(content)
    os.replace(tmp, dest)
    return len(data)


def cmd_extract(a):
    z = open_zip(a.url)
    ms = members_for(z, split_list(a.splits))
    print(f"{len(ms)} members to check/extract into {a.out}", flush=True)
    done = got = 0
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        futs = [ex.submit(fetch_member, a.url, m, a.out) for m in ms]
        for f in cf.as_completed(futs):
            got += f.result()  # raises on any failure: fail loudly
            done += 1
            if done % 500 == 0:
                print(f"  {done}/{len(ms)} files, {got / 1e9:.2f} GB fetched", flush=True)
    print(f"extracted: {done} files, {got / 1e9:.2f} GB fetched this run")


def cmd_verify(a):
    ok = True
    for s in split_list(a.splits):
        p = os.path.join(a.out, "COCO", f"{s}.json")
        if not os.path.exists(p):
            print(f"FAIL {s}: {p} missing")
            ok = False
            continue
        coco = json.load(open(p))
        n = len(coco["images"])
        missing = [im["file_name"] for im in coco["images"]
                   if not os.path.exists(os.path.join(a.out, "PNG", im["file_name"]))]
        good = n == EXPECTED_IMAGES[s] and not missing and len(coco["categories"]) == 11
        print(f"{'OK  ' if good else 'FAIL'} {s}: {n} images (expected {EXPECTED_IMAGES[s]}), "
              f"{len(coco['annotations'])} boxes, {len(coco['categories'])} classes, {len(missing)} PNGs missing")
        ok &= good
    sys.exit(0 if ok else 1)


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("plan"); q.add_argument("url"); q.add_argument("splits")
    q = sub.add_parser("extract"); q.add_argument("url"); q.add_argument("splits"); q.add_argument("out")
    q.add_argument("-j", "--jobs", type=int, default=8)
    q = sub.add_parser("verify"); q.add_argument("out"); q.add_argument("splits")
    a = p.parse_args()
    {"plan": cmd_plan, "extract": cmd_extract, "verify": cmd_verify}[a.cmd](a)


if __name__ == "__main__":
    main()
