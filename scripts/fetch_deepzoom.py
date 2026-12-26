#!/usr/bin/env python3
"""Fetch a full-resolution image from FS deepzoomcloud without CDP.

Usage:
  python3 fetch_deepzoom.py "<base_url>" <out.jpg> [max_level] [tile_px]

  base_url = https://sg30p0.familysearch.org/service/records/storage/deepzoomcloud/dz/v1/<ID>
  (tile URL pattern: <base>/image_files/<level>_<x>_<y>.jpg)

Auto-detects the max level (probes (0,0) tiles), then the grid extent
(probes row/col edges), downloads all tiles and stitches them with PIL.

Polite: small delay between tiles; aborts on repeated 403 (auth needed).
"""
import io, os, sys, time, urllib.request

UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
DELAY = 0.12
MAX_TILES = 600


def get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:
        return -1, str(e).encode()


def probe(base, level, x, y, tile):
    # FS pattern: <base>/image_files/<level>/<x>_<y>.jpg  (level in subfolder!)
    st, _ = get(f"{base}/image_files/{level}/{x}_{y}.jpg")
    return st


def detect_max_level(base, tile, hint=None):
    hi = 16
    if hint:
        hi = min(hint + 1, 16)
    best = None
    for lv in range(8, hi + 1):
        st, _ = probe(base, lv, 0, 0, tile)
        if st == 200:
            best = lv
        # NO break — FS may skip levels (e.g. only 9 and 12); collect max valid
    return best


def detect_extent(base, level, tile, max_x=48, max_y=48):
    # find rightmost col with a valid tile on row 0
    x_max = 0
    for x in range(max_x):
        st, _ = probe(base, level, x, 0, tile)
        if st == 200:
            x_max = x
        else:
            break
    y_max = 0
    for y in range(max_y):
        st, _ = probe(base, level, 0, y, tile)
        if st == 200:
            y_max = y
        else:
            break
    return x_max, y_max


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    base = sys.argv[1].rstrip("/")
    out = sys.argv[2]
    hint_level = int(sys.argv[3]) if len(sys.argv) > 3 else None
    tile = 256

    from PIL import Image

    print(f"[i] base: {base}")
    level = detect_max_level(base, tile, hint_level)
    if level is None:
        print("[!] max level not found (auth/403?) — abort")
        sys.exit(2)
    print(f"[i] max level = {level} (grid {2**level}x{2**level})")

    x_max, y_max = detect_extent(base, level, tile)
    n = (x_max + 1) * (y_max + 1)
    print(f"[i] extent: x 0..{x_max}, y 0..{y_max} => {n} tiles")
    if n > MAX_TILES:
        print(f"[!] too many tiles ({n} > {MAX_TILES}) — abort (raise max_level hint?)")
        sys.exit(3)

    W, H = tile * (x_max + 1), tile * (y_max + 1)
    canvas = Image.new("RGB", (W, H), (255, 255, 255))
    t0 = time.time()
    for y in range(y_max + 1):
        for x in range(x_max + 1):
            url = f"{base}/image_files/{level}_{x}_{y}.jpg"
            st, data = get(url)
            if st != 200 or len(data) < 50:
                print(f"[w] tile {level}_{x}_{y}: HTTP {st} (skipped, stays white)")
                continue
            try:
                im = Image.open(io.BytesIO(data)).convert("RGB")
                if im.size != (tile, tile):
                    im = im.resize((tile, tile))
                canvas.paste(im, (x * tile, y * tile))
            except Exception as e:
                print(f"[w] tile {level}_{x}_{y}: decode error {e}")
            time.sleep(DELAY)
    canvas.save(out, quality=92)
    print(f"[ok] {out} {canvas.size[0]}x{canvas.size[1]} in {time.time()-t0:.1f}s ({n} tiles)")


if __name__ == "__main__":
    main()
