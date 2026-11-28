#!/usr/bin/env python3
"""Fetch only the TextBite *test* pages from the 11.7 GB textbite-dataset.zip with HTTP range requests.

Standard library only. Run with `python3 -I`.

    python3 -I textbite_zip.py plan    URL                 # bytes needed for coco/test.json + test images
    python3 -I textbite_zip.py extract URL OUT [-j 8]       # writes OUT/coco/test.json and OUT/images/*.jpg
    python3 -I textbite_zip.py verify  OUT                  # every image named in coco/test.json is present

Layout of the archive (central directory read on 2026-11-28, record 15746283, v1.0.2):
  coco/{dev,test}.json, images/<uuid>.jpg (8,450 files), pagexml/, alto/.
coco/test.json names 964 images (TextBite README: "The test subset contains 964 pages").
Every member is CRC-32 checked; files already present with the right size are skipped (resume).
Zenodo answered range requests with 206 when this was written.
"""
import argparse
import concurrent.futures as cf
import json
import os
import struct
import sys
import time
import urllib.request
import zlib

UA = {"User-Agent": "layout-kb-downloader"}
N_TEST = 964


def get_range(url, a, b, tries=5):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers={**UA, "Range": f"bytes={a}-{b}"})
            with urllib.request.urlopen(req, timeout=300) as r:
                if r.status != 206:
                    raise RuntimeError(f"server answered {r.status}, not 206 (no range support?)")
                data = r.read()
            if len(data) != b - a + 1:
                raise RuntimeError(f"short read {len(data)} of {b - a + 1}")
            return data
        except Exception as e:  # retry with back-off
            if k == tries - 1:
                raise
            print(f"  retry {k + 1} for bytes {a}-{b}: {e!r}", file=sys.stderr)
            time.sleep(2 ** k)


def central_directory(url):
    req = urllib.request.Request(url, method="HEAD", headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        size = int(r.headers["Content-Length"])
    tail = get_range(url, max(0, size - 70000), size - 1)
    i = tail.rfind(b"PK\x06\x06")
    if i >= 0:
        cd_size, cd_off = struct.unpack("<QQ", tail[i + 40:i + 56])
    else:
        i = tail.rfind(b"PK\x05\x06")
        cd_size, cd_off = struct.unpack("<II", tail[i + 12:i + 20])
    cd = get_range(url, cd_off, cd_off + cd_size - 1)
    members, p = {}, 0
    while p < len(cd) and cd[p:p + 4] == b"PK\x01\x02":
        meth, = struct.unpack("<H", cd[p + 10:p + 12])
        crc, csz, usz = struct.unpack("<III", cd[p + 16:p + 28])
        nl, el, cl = struct.unpack("<HHH", cd[p + 28:p + 34])
        off, = struct.unpack("<I", cd[p + 42:p + 46])
        name = cd[p + 46:p + 46 + nl].decode("utf-8")
        ex, q = cd[p + 46 + nl:p + 46 + nl + el], 0
        while q + 4 <= len(ex):  # ZIP64 extra field
            hid, hl = struct.unpack("<HH", ex[q:q + 4])
            if hid == 1:
                vals = list(struct.unpack("<" + "Q" * (hl // 8), ex[q + 4:q + 4 + hl]))
                if usz == 0xFFFFFFFF:
                    usz = vals.pop(0)
                if csz == 0xFFFFFFFF:
                    csz = vals.pop(0)
                if off == 0xFFFFFFFF:
                    off = vals.pop(0)
            q += 4 + hl
        members[name] = {"method": meth, "crc": crc, "csize": csz, "size": usz, "offset": off}
        p += 46 + nl + el + cl
    return size, members


def fetch(url, name, m, out):
    dest = os.path.join(out, name)
    if os.path.isfile(dest) and os.path.getsize(dest) == m["size"]:
        return 0
    head = get_range(url, m["offset"], m["offset"] + 29)
    nl, el = struct.unpack("<HH", head[26:30])
    start = m["offset"] + 30 + nl + el
    data = get_range(url, start, start + m["csize"] - 1) if m["csize"] else b""
    if m["method"] == 8:
        data = zlib.decompress(data, -15)
    elif m["method"] != 0:
        raise RuntimeError(f"{name}: unsupported compression {m['method']}")
    if len(data) != m["size"] or (zlib.crc32(data) & 0xFFFFFFFF) != m["crc"]:
        raise RuntimeError(f"{name}: size or CRC-32 mismatch")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    tmp = dest + ".part"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, dest)
    return m["csize"]


def test_names(test_json):
    d = json.load(open(test_json, encoding="utf-8"))
    return ["images/" + i["file_name"] for i in d["images"]]


def cmd_plan(a):
    size, mem = central_directory(a.url)
    print(f"archive {size} bytes, {len(mem)} members")
    print(f"coco/test.json: {mem['coco/test.json']['csize']} bytes compressed")
    print("image bytes need coco/test.json first; run extract")


def cmd_extract(a):
    size, mem = central_directory(a.url)
    fetch(a.url, "coco/test.json", mem["coco/test.json"], a.out)
    names = test_names(os.path.join(a.out, "coco", "test.json"))
    if len(names) != N_TEST:
        sys.exit(f"ERROR: coco/test.json names {len(names)} images, expected {N_TEST}")
    miss = [n for n in names if n not in mem]
    if miss:
        sys.exit(f"ERROR: {len(miss)} test images not in the archive, e.g. {miss[:3]}")
    total = sum(mem[n]["csize"] for n in names)
    print(f"fetching {len(names)} test images, {total} bytes (compressed) ...", flush=True)
    done = 0
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        futs = {ex.submit(fetch, a.url, n, mem[n], a.out): n for n in names}
        for k, f in enumerate(cf.as_completed(futs), 1):
            done += f.result()
            if k % 100 == 0:
                print(f"  {k}/{len(names)} images, {done} bytes this run", flush=True)
    print("extract done")


def cmd_verify(a):
    names = test_names(os.path.join(a.out, "coco", "test.json"))
    miss = [n for n in names if not os.path.isfile(os.path.join(a.out, n))]
    if len(names) != N_TEST or miss:
        sys.exit(f"ERROR: {len(names)} names in test.json (expected {N_TEST}); {len(miss)} images missing")
    print(f"verify ok: {len(names)} test images")


def main():
    p = argparse.ArgumentParser()
    s = p.add_subparsers(dest="cmd", required=True)
    q = s.add_parser("plan"); q.add_argument("url")
    q = s.add_parser("extract"); q.add_argument("url"); q.add_argument("out"); q.add_argument("-j", "--jobs", type=int, default=8)
    q = s.add_parser("verify"); q.add_argument("out")
    a = p.parse_args()
    {"plan": cmd_plan, "extract": cmd_extract, "verify": cmd_verify}[a.cmd](a)


if __name__ == "__main__":
    main()
