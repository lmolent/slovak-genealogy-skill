#!/usr/bin/env python3
"""Download full-resolution FamilySearch deep-zoom images using session cookies.

NO CDP, NO browser MCP, NO password handling. Reads only an already-exported
cookie line (e.g. /tmp/fs_cookies.txt from a logged-in Camoufox tab) and the
frame->APID map produced earlier (see fs_das_apids.py).

Example:

Stale 200px thumbnails (`*_thumb_p200.jpg`) are deleted on a successful stitch
so integration verification sees only full-res images.

Options: --level 12 (default; auto-detected downward if missing), --workers 4,
--skip-good (keep existing files >100 KB), --dry-run (probe only).
"""
import argparse
import io
import json
import os
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests
from PIL import Image

ORIGIN = "https://sg30p0.familysearch.org"
BASE = ORIGIN + "/service/records/storage/deepzoomcloud/dz/v1"
TILE = 256  # FS tiles are 257x257; the last row/col is a 1px overlap -> crop
UA = ("Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")
MAX_TILES = 320
_local = threading.local()


def load_cookies(path):
    raw = open(path, encoding="utf-8").read().strip()
    cookies = dict(kv.split("=", 1) for kv in raw.replace("\n", "; ").split("; ") if "=" in kv)
    if not any(k in cookies for k in ("fssessionid", "TAsessionID", "ts_tab")):
        raise RuntimeError(f"No FamilySearch session cookies found in {path}")
    return cookies


def session(cookies):
    s = getattr(_local, "s", None)
    if s is None:
        s = requests.Session()
        s.cookies.update(cookies)
        s.headers.update({"User-Agent": UA, "Referer": "https://www.familysearch.org/"})
        _local.s = s
    return s


def get(url, cookies, tries=3, timeout=25):
    for attempt in range(tries):
        try:
            r = session(cookies).get(url, timeout=timeout)
            if r.status_code == 200 and len(r.content) > 100:
                return r.status_code, r.content
            if r.status_code in (401, 403):
                return r.status_code, b""
        except Exception:
            pass
        if attempt + 1 < tries:
            time.sleep(0.4 * (attempt + 1))
    return -1, b""


def tile_url(apid, level, x, y):
    return f"{BASE}/apid:{apid}/image_files/{level}/{x}_{y}.jpg"


def probe_level(apid, cookies, hint=12):
    for lv in ([hint] + [n for n in range(12, 7, -1) if n != hint]):
        st, data = get(tile_url(apid, lv, 0, 0), cookies, tries=2)
        if st == 200 and len(data) > 100:
            return lv
    return None


def find_extent(apid, level, cookies, limit=48):
    """Tiles are served until the image edge; first 404 ends the row/column."""
    def edge(axis):
        last = 0
        for n in range(1, limit):
            x, y = (n, 0) if axis == "x" else (0, n)
            st, _ = get(tile_url(apid, level, x, y), cookies, tries=2)
            if st != 200:
                break
            last = n
        return last
    return edge("x"), edge("y")


def fetch_one(frame, apid, args, cookies):
    out = os.path.join(args.out_dir, f"{args.prefix}{frame}.jpg")
    if args.skip_good and os.path.exists(out) and os.path.getsize(out) > 100_000:
        return {"frame": frame, "status": "skipped-good", "file": out,
                "bytes": os.path.getsize(out)}
    level = probe_level(apid, cookies, args.level)
    if not level:
        return {"frame": frame, "status": "NO_LEVEL (cookies/APID?)", "apid": apid}
    x_max, y_max = find_extent(apid, level, cookies)
    n = (x_max + 1) * (y_max + 1)
    if n > MAX_TILES:
        return {"frame": frame, "status": f"GRID_TOO_BIG {n}", "apid": apid}
    canvas = Image.new("RGB", ((x_max + 1) * TILE, (y_max + 1) * TILE), "white")
    missing = []
    jobs = [(x, y) for y in range(y_max + 1) for x in range(x_max + 1)]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = {pool.submit(get, tile_url(apid, level, x, y), cookies): (x, y)
                   for x, y in jobs}
        for fut in as_completed(futures):
            x, y = futures[fut]
            st, data = fut.result()
            if st != 200:
                missing.append(f"{x}_{y}:{st}")
                continue
            try:
                im = Image.open(io.BytesIO(data)).convert("RGB")
                canvas.paste(im.crop((0, 0, min(TILE, im.width), min(TILE, im.height))),
                             (x * TILE, y * TILE))
            except Exception as exc:
                missing.append(f"{x}_{y}:decode({exc})")
    if len(missing) > n // 4:
        return {"frame": frame, "status": "TOO_MANY_MISSING_TILES",
                "apid": apid, "missing": missing[:10]}
    # Low-res 200px thumbnails are superseded by full-res; remove any stale one
    # so verify_downloads.py does not flag it as a failed capture (<50 KB).
    thumb = out.replace(".jpg", "_thumb_p200.jpg")
    if os.path.exists(thumb):
        os.remove(thumb)
    os.makedirs(args.out_dir, exist_ok=True)
    canvas.save(out, "JPEG", quality=92, subsampling=0)
    return {"frame": frame, "status": "OK", "apid": apid, "level": level,
            "grid": f"{x_max+1}x{y_max+1}", "tiles": n, "missing": len(missing),
            "size": f"{canvas.width}x{canvas.height}",
            "bytes": os.path.getsize(out), "file": out}


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cookies", required=True, help="explicit path to exported cookie file (never a shared /tmp default)")
    p.add_argument("--apid-map", default="apid_map.json")
    p.add_argument("--out-dir", default=".")
    p.add_argument("--prefix", default="img")
    p.add_argument("--frames", required=True, help="explicit range, e.g. 590-602 or 590,591,595")
    p.add_argument("--level", type=int, default=12)
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--skip-good", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    cookies = load_cookies(args.cookies)
    data = json.load(open(args.apid_map, encoding="utf-8"))
    apids = data["apids"]
    if "," in args.frames:
        frames = [int(x) for x in args.frames.split(",")]
    elif "-" in args.frames:
        a, b = (int(x) for x in args.frames.split("-"))
        frames = list(range(a, b + 1))
    else:
        frames = [int(args.frames)]
    if args.dry_run:
        for f in frames:
            apid = apids[str(f)]
            lv = probe_level(apid, cookies, args.level)
            print(f"{f}: level={lv} apid={apid}")
        return
    results = []
    t0 = time.time()
    for f in frames:
        apid = apids.get(str(f))
        if not apid:
            print(f"[!] frame {f}: no APID in map", file=sys.stderr)
            continue
        r = fetch_one(f, apid, args, cookies)
        results.append(r)
        print(json.dumps(r, ensure_ascii=False), flush=True)
    print(f"[done] {len(results)} frames in {time.time()-t0:.1f}s — "
          f"OK={sum(r['status']=='OK' for r in results)}", flush=True)


if __name__ == "__main__":
    main()
