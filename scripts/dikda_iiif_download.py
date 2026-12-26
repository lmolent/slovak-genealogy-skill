#!/usr/bin/env python3
"""DIKDA/SNK IIIF full-resolution page downloader (Reuss snkJ 4014 and other Kramerius docs).

Auth model (verified 2026-12-12): IIIF endpoints on dikda.snk.sk reject cookie-only
requests (403); they accept a Keycloak Bearer JWT (Authorization header) OR the same
JWT as `?access_token=<jwt>` query param. Cookies alone are NOT enough.

The JWT lives in the app's localStorage as `auth.token.snk` (1 h lifetime). Export it
from an authenticated Camoufox tab to a file (mode 600), then run this script.
It is idempotent: existing valid JPEGs (>=50 KB, JPEG SOI magic) are skipped, so a
re-run after token expiry fills only the gaps.

Usage:
  python3 scripts/dikda_iiif_download.py \
    --doc-uuid uuid:16d867bd-f9a3-40f0-b211-52ff4e5d82f2 \
    --outdir downloads/<collection> \
    --token-file /tmp/dikda_dl/token.txt \
    --prefix P --pad 3 --expected 230 --rate 1.5
"""
import argparse
import json
import re
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = ("Mozilla/5.0 (X11; Linux x86_64; rv:132.0) Gecko/20100101 Firefox/132.0")
MIN_VALID_BYTES = 50_000
SEARCH_API = "https://dikda.snk.sk/search/api/client/v7.0/search"
IIIF_BASE = "https://dikda.snk.sk/search/iiif"


def http_get(url, headers=None, timeout=90):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
    return urllib.request.urlopen(req, timeout=timeout)


def is_valid_jpeg(path):
    if not os.path.exists(path) or os.path.getsize(path) < MIN_VALID_BYTES:
        return False
    with open(path, "rb") as f:
        return f.read(3) == b"\xff\xd8\xff"


def fetch_pid_list(doc_uuid, token):
    q = f'own_parent.pid:"{doc_uuid}"'
    url = (SEARCH_API + "?q=" + urllib.parse.quote(q)
           + "&fl=pid,page.number,page.type&sort=rels_ext_index.sort+asc&rows=4000")
    with http_get(url, headers={"Authorization": "Bearer " + token}) as r:
        j = json.load(r)
    docs = (j.get("response") or {}).get("docs") or []
    pages = []
    for d in docs:
        try:
            n = int(str(d["page.number"]).strip("[]"))
        except (KeyError, ValueError):
            continue
        pages.append((n, d["pid"], d.get("page.type", "")))
    pages.sort(key=lambda t: t[0])
    return pages


def write_progress(path, run, ok, total, skipped, failed, last):
    stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    line = (f"{stamp} run={run} downloaded={ok}/{total} skipped_existing={skipped} "
            f"failed_here={len(failed)} failed_list={failed} last={last}\n")
    with open(path, "a") as f:
        f.write(line)
    print("CHECKPOINT " + line.strip(), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--doc-uuid", required=True)
    ap.add_argument("--outdir", required=True)
    ap.add_argument("--token-file", required=True)
    ap.add_argument("--prefix", default="P")
    ap.add_argument("--pad", type=int, default=3)
    ap.add_argument("--expected", type=int, default=0, help="abort if page count != this (0 = no check)")
    ap.add_argument("--rate", type=float, default=1.5, help="seconds between requests")
    ap.add_argument("--start", type=int, default=1)
    ap.add_argument("--end", type=int, default=0, help="0 = last page")
    args = ap.parse_args()

    os.makedirs(args.outdir, exist_ok=True)
    progress_path = os.path.join(args.outdir, "_progress.txt")
    try:
        if os.stat(args.token_file).st_mode & 0o077:
            print(f"WARNING: {args.token_file} is group/other-accessible; "
                  "chmod 600 it (token is a bearer credential).", file=sys.stderr)
    except OSError:
        pass
    token = open(args.token_file).read().strip()

    print(f"Fetching PID list for {args.doc_uuid} ...", flush=True)
    pages = fetch_pid_list(args.doc_uuid, token)
    total = len(pages)
    print(f"PID list: {total} pages", flush=True)
    if args.expected and total != args.expected:
        print(f"ABORT: expected {args.expected} pages, API returned {total}", flush=True)
        sys.exit(2)
    end = args.end or total
    pages = [p for p in pages if args.start <= p[0] <= end]

    run = int(time.time())
    ok = skipped = 0
    failed = []
    consecutive = 0
    last = "-"
    t0 = time.time()

    for idx, (n, pid, ptype) in enumerate(pages):
        if not re.fullmatch(r"[A-Za-z0-9._-]+", pid):
            print(f"SKIP page {n}: unexpected pid {pid!r}", file=sys.stderr)
            failed.append(n)
            continue
        fname = f"{args.prefix}{n:0{args.pad}d}.jpg"
        out = os.path.join(args.outdir, fname)
        if is_valid_jpeg(out):
            skipped += 1
            continue
        url = f"{IIIF_BASE}/{pid}/full/full/0/default.jpg?access_token={urllib.parse.quote(token)}"
        try:
            with http_get(url) as r, open(out, "wb") as f:
                while True:
                    chunk = r.read(65536)
                    if not chunk:
                        break
                    f.write(chunk)
            if not is_valid_jpeg(out):
                os.remove(out)
                raise RuntimeError("invalid/too-small JPEG")
            ok += 1
            consecutive = 0
            last = fname
            print(f"{fname} OK {os.path.getsize(out)//1024} KB ({ok} new, {skipped} skipped, "
                  f"{time.time()-t0:.0f}s)", flush=True)
        except urllib.error.HTTPError as e:
            if e.code == 403:
                print(f"{fname} HTTP 403 — token expired/invalid. STOP; refresh JWT and re-run.", flush=True)
                write_progress(progress_path, run, ok, total, skipped, failed, last)
                sys.exit(3)
            consecutive += 1
            failed.append(n)
            print(f"{fname} HTTP {e.code} FAIL", flush=True)
        except Exception as e:  # network / parse
            consecutive += 1
            failed.append(n)
            print(f"{fname} FAIL {str(e)[:120]}", flush=True)
        if consecutive >= 5:
            print("ABORT: 5 consecutive failures.", flush=True)
            write_progress(progress_path, run, ok, total, skipped, failed, last)
            sys.exit(4)
        if ok and ok % 25 == 0:
            write_progress(progress_path, run, ok, total, skipped, failed, last)
        time.sleep(args.rate)

    write_progress(progress_path, run, ok, total, skipped, failed, last)
    missing = [n for n, _, _ in pages if not is_valid_jpeg(os.path.join(args.outdir, f"{args.prefix}{n:0{args.pad}d}.jpg"))]
    print(f"DONE run={run}: new={ok} skipped={skipped} failed={len(failed)} "
          f"missing_after_run={missing}", flush=True)


if __name__ == "__main__":
    main()