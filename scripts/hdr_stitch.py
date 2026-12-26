#!/usr/bin/env python3
"""Header-band stitcher for FamilySearch deep-zoom (no browser).

Downloads the top-left header band (level L11, tiles x0..{nx-1}, y0..{ny-1})
of census-sheet frames and stitches them into one image per frame. The top
band of FS land-census háarky carries the printed header "Nomen Jurisdictionis
... / Loci Conscripti" plus the handwritten village name.

Usage:
  python3 scripts/hdr_stitch.py \
      --cookies /tmp/fs_cookies.txt \
      --apid-map downloads/<collection>/apid_map_<dgs>_<segment>.json \
      --frames 641-674 --out-dir downloads/headers --label "<collection>"

  (repeat/override map: multiple --apid-map; the first matching frame wins)

Merges per-frame bands into labelled montages for HTR scanning:
  python3 scripts/hdr_stitch.py ... --montage-dir /tmp/hdrm  --batch-size 12
"""
import argparse
import concurrent.futures as cf
import io
import json
import os
import sys

import requests
from PIL import Image, ImageDraw, ImageFont

ORIGIN = "https://sg30p0.familysearch.org"
BASE = ORIGIN + "/service/records/storage/deepzoomcloud/dz/v1/apid"
LEVEL = 11
NX, NY = 6, 2  # header band: tiles x0..5, y0..1
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")
_local_requests = {}


def load_cookies(path):
    raw = open(path, encoding="utf-8").read().strip()
    cookies = dict(kv.split("=", 1) for kv in raw.replace("\n", "; ").split("; ")
                   if "=" in kv)
    if not any(k in cookies for k in ("fssessionid", "TAsessionID", "ts_tab")):
        raise RuntimeError(f"no FS session cookies in {path}")
    return cookies


def session(cookies):
    key = cookies.get("ts_tab", "")[:12]
    if key not in _local_requests:
        s = requests.Session()
        s.cookies.update(cookies)
        s.headers.update({"User-Agent": UA,
                          "Referer": "https://www.familysearch.org/"})
        _local_requests[key] = s
    return _local_requests[key]


def load_apis(path):
    d = json.load(open(path, encoding="utf-8"))
    apids = d.get("apids") or d
    out = {}
    for k, v in apids.items():
        if k in ("dgs", "film", "collection", "notes", "total_images"):
            continue
        fr = int(str(k).lstrip("m_").strip())
        ap = v.get("apid") if isinstance(v, dict) else v
        out[fr] = ap
    return out


def fetch_tile(sess, apid, x, y):
    url = f"{BASE}:{apid}/image_files/{LEVEL}/{x}_{y}.jpg"
    r = sess.get(url, timeout=30)
    if r.status_code == 200 and len(r.content) > 200:
        return x, y, Image.open(io.BytesIO(r.content)).convert("RGB")
    return x, y, None


def label_font():
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",):
        if os.path.exists(p):
            return ImageFont.truetype(p, 56)
    return ImageFont.load_default(size=56)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cookies", required=True)
    ap.add_argument("--apid-map", action="append", required=True)
    ap.add_argument("--frames", required=True, help="641-674 or comma list")
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--montage-dir", default="")
    ap.add_argument("--batch-size", type=int, default=12)
    ap.add_argument("--prefix", default="hdr")
    args = ap.parse_args()

    cookies = load_cookies(args.cookies)
    apis = {}
    for m in args.apid_map:
        apis.update(load_apis(m))
    frames = []
    for part in args.frames.split(","):
        if "-" in part:
            a, b = part.split("-")
            frames += list(range(int(a), int(b) + 1))
        else:
            frames.append(int(part))
    frames = sorted(set(f for f in frames if f in apis))
    missing = [f for f in range(frames[0], frames[-1] + 1) if f not in apis] \
        if frames else []
    if missing:
        print(f"[warn] no apid for frames: {missing[:20]}", file=sys.stderr)
    os.makedirs(args.out_dir, exist_ok=True)
    font = label_font()

    def work(fr):
        apid = apis[fr]
        sess = session(cookies)
        tiles = {}
        with cf.ThreadPoolExecutor(8) as ex:
            futs = [ex.submit(fetch_tile, sess, apid, x, y)
                    for x in range(NX) for y in range(NY)]
            for fu in cf.as_completed(futs):
                x, y, img = fu.result()
                tiles[(x, y)] = img
        got = sum(v is not None for v in tiles.values())
        if got == 0:
            return fr, 0, None
        band = Image.new("RGB", (NX * 256 - 1, NY * 256 - 1), (255, 255, 255))
        for (x, y), img in tiles.items():
            if img:
                band.paste(img, (x * 256, y * 256))
        tag = f"  i={fr}"
        draw = ImageDraw.Draw(band)
        bw = font.getlength(tag)
        draw.rectangle([0, 0, bw + 16, 74], fill="white", outline="black", width=2)
        draw.text((8, 4), tag, fill="black", font=font)
        out = os.path.join(args.out_dir, f"{args.prefix}{fr}.png")
        band.save(out)
        return fr, got, out

    outs = []
    with cf.ThreadPoolExecutor(4) as ex:
        for fr, got, out in ex.map(work, frames):
            print(f"[{'OK' if got else 'FAIL'}] i={fr} tiles={got}/12 -> {out}")
            if got and out:
                outs.append((fr, out))

    if args.montage_dir and outs:
        os.makedirs(args.montage_dir, exist_ok=True)
        for bi in range(0, len(outs), args.batch_size):
            chunk = outs[bi:bi + args.batch_size]
            imgs = [(fr, Image.open(p)) for fr, p in chunk]
            w = max(im.width for _, im in imgs)
            h = sum(im.height for _, im in imgs) + 8 * len(imgs)
            mont = Image.new("RGB", (w, h), (30, 30, 30))
            d = ImageDraw.Draw(mont)
            y = 0
            for fr, im in imgs:
                mont.paste(im, (0, y + 8))
                d.rectangle([0, y, w, y + 8], fill=(220, 200, 60))
                y += im.height + 8
            name = os.path.join(args.montage_dir, f"mont{bi//args.batch_size+1}.png")
            mont.save(name)
            print(f"[montage] {name}: frames {imgs[0][0]}..{imgs[-1][0]} "
                  f"({mont.width}x{mont.height})")


if __name__ == "__main__":
    main()
