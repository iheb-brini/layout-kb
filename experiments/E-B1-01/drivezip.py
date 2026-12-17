"""Read single members of archives on Drive without downloading the archive.

zip: range reads with `rclone cat --offset --count` (central directory, then each member's local header and data).
     Same method as scripts/drive_catalog.py (zip_listing_lines, fetch_zip_members), kept standalone so the pack
     does not need the catalogue's dependencies.
tar.zst parts: stream the first part through zstd and Python's tarfile in stream mode, stop at the wanted member.
"""
import os
import struct
import subprocess
import urllib.request
import tarfile
import zlib

DRIVE_ROOT = "1m1zdWdA8FZT_UfmqJBpGPvaUM-2_50SO"
RC = ["rclone", "--drive-root-folder-id", DRIVE_ROOT, "--low-level-retries", "50"]


def size_of(path):
    out = subprocess.run(RC + ["lsf", "--format", "s", f"gdrive:{path}"], capture_output=True, text=True, check=True).stdout
    return int(out.strip().splitlines()[0])


def md5_of(path):
    out = subprocess.run(RC + ["lsf", "--format", "h", "--hash", "MD5", f"gdrive:{path}"],
                         capture_output=True, text=True, check=True).stdout
    return out.strip().splitlines()[0]


# Optional: DRIVE_HTTP=http://127.0.0.1:PORT points at `rclone serve http gdrive: --read-only` (one long-lived
# process, folder listings cached): each range read then costs one Drive download call instead of a new
# rclone process that lists folders again. Used for the image range reads of E-B1-03.
DRIVE_HTTP = os.environ.get("DRIVE_HTTP")


def rng(path, off, n):
    if DRIVE_HTTP:
        url = f"{DRIVE_HTTP.rstrip('/')}/{urllib.request.quote(path)}"
        for attempt in range(6):
            try:
                req = urllib.request.Request(url, headers={"Range": f"bytes={off}-{off + n - 1}"})
                with urllib.request.urlopen(req, timeout=600) as r:
                    b = r.read()
                if len(b) == n:
                    return b
            except OSError:
                pass
    for attempt in range(4):
        r = subprocess.run(RC + ["cat", "--offset", str(off), "--count", str(n), f"gdrive:{path}"], capture_output=True)
        if r.returncode == 0 and len(r.stdout) == n:
            return r.stdout
    raise RuntimeError(f"range read failed: {path} @{off}+{n}: {r.stderr[-300:]!r}")


def zip_index(path, total=None):
    """name -> (usize, local header offset, csize, method, crc) from the central directory."""
    total = total or size_of(path)
    tail = rng(path, max(0, total - (1 << 17)), min(total, 1 << 17))
    i = tail.rfind(b"PK\x05\x06")
    n_ent, cd_size, cd_off = struct.unpack("<10xHII", tail[i:i + 20])
    j = tail.rfind(b"PK\x06\x07")
    if j >= 0:
        n_ent, cd_size, cd_off = struct.unpack("<32xQQQ", rng(path, struct.unpack("<Q", tail[j + 8:j + 16])[0], 56))
    cd, p, idx = rng(path, cd_off, cd_size), 0, {}
    while p < len(cd) and cd[p:p + 4] == b"PK\x01\x02":
        method = struct.unpack("<H", cd[p + 10:p + 12])[0]
        crc, csize, usize = struct.unpack("<III", cd[p + 16:p + 28])
        nl, el, cl = struct.unpack("<HHH", cd[p + 28:p + 34]); (lho,) = struct.unpack("<I", cd[p + 42:p + 46])
        name = cd[p + 46:p + 46 + nl].decode("utf-8", "replace"); extra = cd[p + 46 + nl:p + 46 + nl + el]; q = 0
        while q + 4 <= len(extra):
            hid, hl = struct.unpack("<HH", extra[q:q + 4])
            if hid == 1:
                v, k = extra[q + 4:q + 4 + hl], 0
                if usize == 0xFFFFFFFF: usize = struct.unpack("<Q", v[k:k + 8])[0]; k += 8
                if csize == 0xFFFFFFFF: csize = struct.unpack("<Q", v[k:k + 8])[0]; k += 8
                if lho == 0xFFFFFFFF: lho = struct.unpack("<Q", v[k:k + 8])[0]
                break
            q += 4 + hl
        idx[name] = (usize, lho, csize, method, crc)
        p += 46 + nl + el + cl
    return idx


def listing_lines(idx):
    """Same line format as $DATA_ROOT/_archives/contents/*.zip.txt (size, name, offset, csize, method, crc)."""
    return [f"{u}\t{n}\t{o}\t{c}\t{m}\t{crc:08x}" for n, (u, o, c, m, crc) in idx.items()]


def zip_member(path, idx, name):
    usize, lho, csize, method, crc = idx[name]
    hdr = rng(path, lho, 30)
    if struct.unpack("<H", hdr[6:8])[0] & 1:
        raise PermissionError(f"{name} in {path} is encrypted (zip password needed)")
    nlen, elen = struct.unpack("<HH", hdr[26:30])
    raw = rng(path, lho + 30 + nlen + elen, csize)
    data = raw if method == 0 else zlib.decompressobj(-15).decompress(raw)
    if (zlib.crc32(data) & 0xFFFFFFFF) != crc or len(data) != usize:
        raise RuntimeError(f"crc/size mismatch for {name} in {path}")
    return data


def tar_zst_first_member(path, want, max_bytes=400_000_000):
    """Stream the start of a (split) tar.zst on Drive and return the bytes of member `want` (must be near the start)."""
    rc = subprocess.Popen(RC + ["cat", "--count", str(max_bytes), f"gdrive:{path}"], stdout=subprocess.PIPE)
    zd = subprocess.Popen(["zstd", "-dc"], stdin=rc.stdout, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    rc.stdout.close()
    data = None
    try:
        with tarfile.open(fileobj=zd.stdout, mode="r|") as tf:
            for m in tf:
                if m.name == want:
                    data = tf.extractfile(m).read()
                    break
    finally:
        for p in (zd, rc):          # our own child processes only
            p.kill(); p.wait()
    if data is None:
        raise RuntimeError(f"{want} not found in the first {max_bytes} B of {path}")
    return data
