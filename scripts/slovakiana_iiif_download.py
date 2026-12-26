#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Slovakiana.sk IIIF downloader (generic, manifest-driven).

Bez auth: full-res IIIF funguje anonymne. Idempotentný: existujúce
platné JPEG (>= 50 KB, JPEG SOI magic) sa preskočia.
Varianty URL sa skúšajú A→B→C; úspešný variant sa cache-ne len
na beh. Prázdne odpovede (< 5 KB, typicky ~575 B placeholder
pre CAIR_FILE_2/3/5/6) sa NEUKLADAJÚ — logujú sa ako "blank"
(znamená to, že hárok fyzicky nemá túto stranu).

Manifest (JSON):
  {
    "url_patterns": ["https://<host>/...doid=doid-{doid}_fileid=CAIR_FILE_{n}"],
    "outdir": "downloads/<collection>",
    "items": [
      {"doid": "doid-XXXX", "fileid": "CAIR_FILE_1", "filename": "house1_side1.jpg"}
    ]
  }
{doid} = doid bez prefixu "doid-", {n} = číslo z fileid (CAIR_FILE_N).

Použitie:
  python3 scripts/slovakiana_iiif_download.py --manifest manifest.json
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

UA = ("Mozilla/5.0 (X11; Linux 86_64; rv:132.0) Gecko/20100101 Firefox/132.0")
MIN_VALID_BYTES = 50_000   # reálny sken = 2–3 MB; blank placeholder = 575 B
BLANK_THRESHOLD = 5_000    # < 5 KB = prázdny placeholder


def is_valid_jpeg(path):
    if not os.path.exists(path) or os.path.getsize(path) < MIN_VALID_BYTES:
        return False
    with open(path, "rb") as f:
        return f.read(2) == b"\xff\xd8"


def fetch(url, timeout=60):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def main():
    ap = argparse.ArgumentParser(description="Download Slovakiana IIIF pages from a manifest")
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--outdir", default=None)
    ap.add_argument("--rate", type=float, default=1.0, help="pauza medzi požiadavkami (s)")
    ap.add_argument("--report", default=None)
    args = ap.parse_args()

    man = json.load(open(args.manifest, encoding="utf-8"))
    # Security: manifest is untrusted input. Only https URL patterns and
    # plain basenames may be written — never paths outside outdir.
    for pat in man["url_patterns"]:
        if not pat.startswith("https://"):
            raise SystemExit(f"refusing non-https url_pattern: {pat!r}")
    outdir = os.path.abspath(args.outdir or man.get("outdir", "downloads/slovakiana"))
    os.makedirs(outdir, exist_ok=True)
    report_path = args.report or os.path.join(outdir, "download_report.json")
    report = {}
    if os.path.exists(report_path):
        report = json.load(open(report_path, encoding="utf-8"))

    ok = blank = failed = skipped = 0
    variant_idx = None  # úspešný variant sa cache-ne len na beh
    for item in man["items"]:
        if os.path.basename(item["filename"]) != item["filename"] or not item["filename"]:
            raise SystemExit(f"refusing non-basename filename: {item['filename']!r}")
        path = os.path.join(outdir, item["filename"])
        if os.path.commonpath([os.path.abspath(path), outdir]) != outdir:
            raise SystemExit(f"refusing path outside outdir: {item['filename']!r}")
        key = item["filename"]
        if is_valid_jpeg(path):
            skipped += 1
            report.setdefault(key, {"status": "ok_cached", "file": item["filename"]})
            continue
        urls = []
        for i, pat in enumerate(man["url_patterns"]):
            urls.append((i, pat.format(doid=item["doid"].replace("doid-", ""),
                                       n=item["fileid"].split("_")[-1])))
        if variant_idx is not None:  # overený variant ako prvý
            urls.sort(key=lambda x: 0 if x[0] == variant_idx else 1)
        data = None
        used = None
        for i, u in urls:
            try:
                b = fetch(u)
            except (urllib.error.HTTPError, urllib.error.URLError, OSError) as e:
                report[key] = {"status": "failed", "url": u, "error": str(e)[:200]}
                failed += 1
                continue
            if len(b) < BLANK_THRESHOLD:
                report[key] = {"status": "blank", "url": u, "bytes": len(b),
                               "note": "IIIF placeholder — hárok fyzicky nemá túto stranu"}
                blank += 1
                data = b"__BLANK__"
                break
            if b[:2] == b"\xff\xd8" and len(b) >= MIN_VALID_BYTES:
                data, used = b, i
                break
            report[key] = {"status": "failed", "url": u,
                           "error": f"neplatný JPEG/veľkosť {len(b)} B"}
            failed += 1
        if data in (None, b"__BLANK__"):
            continue
        with open(path, "wb") as f:
            f.write(data)
        ok += 1
        variant_idx = used
        report[key] = {"status": "ok", "file": item["filename"],
                       "bytes": len(data), "variant": used, "url": urls[used][1]}
        print(f"OK  {key}  {len(data)//1024} kB  variant={used}")
        time.sleep(args.rate)

    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    print(f"\nok={ok} cached={skipped} blank={blank} failed={failed}")
    print(f"report: {report_path}")
    if failed:
        sys.exit(2)


if __name__ == "__main__":
    main()
