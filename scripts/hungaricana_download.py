#!/usr/bin/env python3
"""Download full-resolution pages from Hungaricana archives (ArcGIS-style tile service).

Reverse-engineered from static-cdn.hungaricana.hu/apps/hungaricana/static/imageview/js/arcimageview-compiled.*.js
(2026-11-26, verified against 5 tile URLs captured live in the browser):

  tile URL = https://static-cdn.hungaricana.hu/tile/image/{path}/{file}/{hex}
  hex      = hex(AES-128-ECB( utf8( str(f%100) + "|" + zoom + "|" + x + "|" + yUrl ) padded with '*' to 16 )
  key      = utf8("dGhpcyBpcyBubyBr")          (16 bytes, fixed)
  f        = sum of char codes of "{path}/{file}"  (NO trailing slash after the file)
  yUrl     = 0 for the TOP row .. nY-1 for the bottom row
  grid     = max zoom G: while 512*2^k < max(W,H): k++  ->  G=k, tile size 512,
             nX = ceil(W/512), nY = ceil(H/512)

The image-list endpoint needs a fresh signed token (time+ctrl) that is embedded in the
viewer page HTML, so we fetch the viewer page first and parse `files_url` from it.

Usage:
  python3 scripts/hungaricana_download.py --slug nograd-bank \
      --path urberi/Neogradiensis/Bank \
      --outdir downloads/<collection> \
      --prefix bank [--pages 1-45] [--quality 90]
"""
import argparse
import json
import math
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
CDN = "https://static-cdn.hungaricana.hu"
# Collection can be 'urberi' (Theresian tables) or 'urbarium' (Urbaria et
# Conscriptiones, e.g. MNL OL E 156-a conscriptions for a given parish).
COLLECTION = "urberi"
VIEWER = "https://archives.hungaricana.hu/hu/{collection}/view/{slug}/?document=1"
TILE_SIZE = 512
# PUBLIC client-side key shipped in Hungaricana's viewer JS (arcimageview,
# "Sc" constructor) — NOT an auth credential, not secret. It only encrypts
# tile coordinates (zoom/x/y) for the public tile CDN. See SECURITY.md.
PUBLIC_CLIENT_KEY = b"dGhpcyBpcyBubyBr"  # 16 bytes

# ---------------------------------------------------------------- AES-128 (ECB)
SBOX = bytes.fromhex(
    "637c777bf26b6fc53001672bfed7ab76ca82c97dfa5947f0add4a2af9ca472c0"
    "b7fd9326363ff7cc34a5e5f171d8311504c723c31896059a071280e2eb27b275"
    "09832c1a1b6e5aa0523bd6b329e32f8453d100ed20fcb15b6acbbe394a4c58cf"
    "d0efaafb434d338545f9027f503c9fa851a3408f929d38f5bcb6da2110fff3d2"
    "cd0c13ec5f974417c4a77e3d645d197360814fdc222a908846eeb814de5e0bdb"
    "e0323a0a4906245cc2d3ac629195e479e7c8376d8dd54ea96c56f4ea657aae08"
    "ba78252e1ca6b4c6e8dd741f4bbd8b8a703eb5664803f60e613557b986c11d9e"
    "e1f8981169d98e949b1e87e9ce5528df8ca1890dbfe6426841992d0fb054bb16")
RCON = [0x01, 0x02, 0x04, 0x08, 0x10, 0x20, 0x40, 0x80, 0x1B, 0x36]


def _xtime(a: int) -> int:
    return ((a << 1) ^ 0x1B) & 0xFF if a & 0x80 else (a << 1) & 0xFF


def _key_expansion(key: bytes):
    w = [list(key[4 * i:4 * i + 4]) for i in range(4)]
    for i in range(4, 44):
        t = list(w[i - 1])
        if i % 4 == 0:
            t = t[1:] + t[:1]
            t = [SBOX[b] for b in t]
            t[0] ^= RCON[i // 4 - 1]
        w.append([w[i - 4][j] ^ t[j] for j in range(4)])
    return w


def _encrypt_block(block: bytes, w) -> bytes:
    st = [list(block[4 * c:4 * c + 4]) for c in range(4)]  # st[col][row]
    for c in range(4):
        for r in range(4):
            st[c][r] ^= w[c][r]

    def sub_shift():
        for c in range(4):
            for r in range(4):
                st[c][r] = SBOX[st[c][r]]
        for r in range(1, 4):
            row = [st[c][r] for c in range(4)]
            row = row[r:] + row[:r]
            for c in range(4):
                st[c][r] = row[c]

    for rnd in range(1, 10):
        sub_shift()
        for c in range(4):
            a0, a1, a2, a3 = st[c]
            st[c] = [
                _xtime(a0) ^ _xtime(a1) ^ a1 ^ a2 ^ a3,
                a0 ^ _xtime(a1) ^ _xtime(a2) ^ a2 ^ a3,
                a0 ^ a1 ^ _xtime(a2) ^ _xtime(a3) ^ a3,
                _xtime(a0) ^ a0 ^ a1 ^ a2 ^ _xtime(a3),
            ]
        for c in range(4):
            for r in range(4):
                st[c][r] ^= w[rnd * 4 + c][r]
    sub_shift()
    for c in range(4):
        for r in range(4):
            st[c][r] ^= w[40 + c][r]
    out = bytearray(16)
    for c in range(4):
        for r in range(4):
            out[4 * c + r] = st[c][r]
    return bytes(out)


def _aes_ecb(data: bytes, w) -> bytes:
    return b"".join(_encrypt_block(data[i:i + 16], w) for i in range(0, len(data), 16))


# ---------------------------------------------------------------- HTTP helpers
def http_get(url: str, timeout: int = 60, retries: int = 3) -> bytes:
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"GET failed after {retries} tries: {url} ({last})")


def get_files_url(slug: str, collection: str = COLLECTION) -> str:
    url = VIEWER.format(slug=slug, collection=collection)
    html = http_get(url).decode("utf-8", "replace")
    m = re.search(r'files_url:\s*"([^"]+)"', html)
    if not m:
        raise RuntimeError(f"files_url not found in viewer page for slug={slug} ({url})")
    return m.group(1)


def get_image_list(files_url: str):
    parsed = urllib.parse.urlparse(files_url)
    if parsed.scheme != "https" or parsed.netloc not in (
            "static-cdn.hungaricana.hu", "archives.hungaricana.hu"):
        raise RuntimeError(f"refusing unexpected files_url host: {parsed.netloc!r}")
    return json.loads(http_get(files_url).decode("utf-8"))


def get_image_size(path: str, file: str):
    data = http_get(f"{CDN}/tile/imagesize/{path}/{file}")
    return json.loads(data)


def tile_url(path: str, file: str, zoom: int, x: int, y_url: int) -> str:
    p = f"{path}/{file}"
    f = sum(ord(ch) for ch in p)
    s = f"{f % 100}|{zoom}|{x}|{y_url}"
    while len(s) % 16:
        s += "*"
    w = _key_expansion(PUBLIC_CLIENT_KEY)
    return f"{CDN}/tile/image/{p}/" + _aes_ecb(s.encode("utf-8"), w).hex()


# ---------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--slug", required=True, help="viewer slug, e.g. nograd-bank")
    ap.add_argument("--path", required=True, help="CDN path, e.g. urberi/Neogradiensis/Bank")
    ap.add_argument("--collection", default="urberi", choices=["urberi", "urbarium"],
                    help="Hungaricana collection: urberi (Theresian) or urbarium (E 156-a)")
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--prefix", default="page")
    ap.add_argument("--pages", default="all", help="'all' or range like 1-45 or list 1,2,3")
    ap.add_argument("--quality", type=int, default=90)
    args = ap.parse_args()

    from PIL import Image  # deferred so --help works without PIL

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    files_url = get_files_url(args.slug, args.collection)
    files = get_image_list(files_url)
    print(f"image list: {len(files)} files", file=sys.stderr)

    # Strip trailing slash from path (the viewer HTML includes it but the CDN
    # endpoint does NOT expect double slashes)
    args.path = args.path.rstrip("/")

    def _file_num(file):
        """Extract the numeric page/image index from a filename.
        Works with both numeric prefixes (00000001.jpg) and
        pagina-prefixed files (pagina_001.ecw, pagina__001.ecw)."""
        m = re.search(r'\d+', file)
        return int(m.group()) if m else 0

    if args.pages != "all":
        if "-" in args.pages:
            a, b = (int(x) for x in args.pages.split("-"))
            keep = set(range(a, b + 1))
        else:
            keep = {int(x) for x in args.pages.split(",")}
        files = [f for f in files if _file_num(f) in keep]

    ok = fail = 0
    for idx, file in enumerate(files, 1):
        num = _file_num(file)
        dest = outdir / f"{args.prefix}_{num:03d}.jpg"
        if dest.exists() and dest.stat().st_size > 5000:
            print(f"[{idx}/{len(files)}] {file} SKIP (exists)", file=sys.stderr)
            ok += 1
            continue
        size = get_image_size(args.path, file)
        W, H = size["width"], size["height"]
        G, d = 0, TILE_SIZE
        while d < max(W, H):
            d *= 2
            G += 1
        nX, nY = math.ceil(W / TILE_SIZE), math.ceil(H / TILE_SIZE)
        canvas = Image.new("RGB", (nX * TILE_SIZE, nY * TILE_SIZE))
        for y in range(nY):
            for x in range(nX):
                url = tile_url(args.path, file, G, x, y)
                data = http_get(url)
                if not data.startswith(b"\xff\xd8"):
                    raise RuntimeError(f"tile not JPEG: {url} (first bytes {data[:20]!r})")
                tile = Image.open(__import__("io").BytesIO(data))
                canvas.paste(tile.convert("RGB"), (x * TILE_SIZE, y * TILE_SIZE))
                time.sleep(0.03)
        canvas = canvas.crop((0, 0, W, H))
        canvas.save(dest, "JPEG", quality=args.quality)
        ok += 1
        print(f"[{idx}/{len(files)}] {file} {W}x{H} -> {dest.name} ({dest.stat().st_size} bytes)",
              file=sys.stderr)
        time.sleep(0.1)
    print(f"DONE ok={ok} fail={fail} dir={outdir}", file=sys.stderr)
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
