#!/usr/bin/env python3
"""Resolve FamilySearch deep-zoom APIDs from the DAS API using exported cookies.

NO browser, NO CDP, NO Camoufox, NO viewer. This is a plain authenticated HTTP
GET against the DAS artifact endpoint -- the same class of request as
fs_cookie_download.py, which already uses local `requests`.

VERIFIED 2026-11-25 (Malinec DGS 005016710, Item 4 / VOL. 864):
  https://www.familysearch.org/das/v2/dgs:005016710.005016710_00693
      -> <nodeData name="005016710_00693" apid="TH-1942-23422-3621-71" ...>

FRAME NUMBERING (critical, source of a past off-by-one):
  DAS uses the ZERO-BASED catalog index `i`, while scanned filenames are
  one-based `m_NNN`. Therefore  m_N  ->  dgs:<DGS>.<DGS>_<N-1:05d>.
  Example: m_694 -> _00693 -> TH-1942-23422-3621-71 (the known anchor).
  Do NOT use _00694 for m_694; that is m_695.

Usage:
  python3 scripts/fs_das_apids.py \
      --cookies /tmp/fs_cookies.txt \
      --dgs 005016710 --film 2344802 \
      --frames 694-709 \
      --out downloads/<fond>/apid_map_<dgs>_<segment>.json \
      --expect 694=TH-1942-23422-3621-71
"""

import argparse
import concurrent.futures
import json
import re
import sys
from pathlib import Path

import requests

DAS = "https://www.familysearch.org/das/v2/dgs:{dgs}.{dgs}_{idx:05d}"
UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "Chrome/126.0 Safari/537.36"
)
APID_RE = re.compile(r'\bapid="([^"]+)"')


def load_cookies(path):
    raw = Path(path).read_text(encoding="utf-8").strip()
    return dict(
        kv.split("=", 1)
        for kv in raw.replace("\n", "; ").split("; ")
        if "=" in kv
    )


def parse_frames(spec):
    """Allow '694-709' and comma lists such as '694,700,709'."""
    out = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return sorted(set(out))


def fetch_one(frame, dgs, cookies, session):
    idx = frame - 1  # DAS is zero-based; m_NNN filenames are one-based.
    url = DAS.format(dgs=dgs, idx=idx)
    try:
        r = session.get(
            url,
            cookies=cookies,
            headers={"User-Agent": UA, "Referer": "https://www.familysearch.org/"},
            timeout=25,
        )
    except Exception as exc:
        return frame, idx, None, f"REQUEST_ERROR {exc}"[:200]
    if r.status_code != 200:
        return frame, idx, None, f"HTTP {r.status_code} {r.text[:120]}"
    m = APID_RE.search(r.text)
    if not m:
        return frame, idx, None, f"NO_APID {r.text[:120]}"
    return frame, idx, m.group(1), None


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--cookies", required=True)
    p.add_argument("--dgs", required=True)
    p.add_argument("--film", default="")
    p.add_argument("--frames", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--collection", default="FamilySearch")
    p.add_argument("--expect", action="append", default=[],
                   help="FRAME=APID anchor check, repeatable")
    p.add_argument("--workers", type=int, default=6)
    a = p.parse_args()

    cookies = load_cookies(a.cookies)
    if not any(k in cookies for k in ("fssessionid", "TAsessionID", "ts_tab")):
        print("BLOCKER: no FamilySearch session cookie in cookie file", file=sys.stderr)
        return 2

    frames = parse_frames(a.frames)
    session = requests.Session()
    results = {}
    errors = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as ex:
        for frame, idx, apid, err in ex.map(
            lambda f: fetch_one(f, a.dgs, cookies, session), frames
        ):
            if apid:
                results[str(frame)] = apid
                print(f"m_{frame} -> _{idx:05d} -> {apid}")
            else:
                errors[str(frame)] = err
                print(f"m_{frame} -> _{idx:05d} -> ERROR {err}", file=sys.stderr)

    for check in a.expect:
        frame, apid = check.split("=", 1)
        got = results.get(frame)
        if got != apid:
            print(
                f"BLOCKER: anchor mismatch m_{frame}: expected {apid}, got {got}",
                file=sys.stderr,
            )
            return 3

    if errors:
        print(
            "BLOCKER: unresolved APIDs "
            + json.dumps(errors, ensure_ascii=False),
            file=sys.stderr,
        )
        return 4

    payload = {
        "collection": a.collection,
        "dgs": a.dgs,
        "film": a.film,
        "total_images": None,
        "apids": results,
        "notes": (
            "DAS zero-based index; m_N -> _0(N-1). Resolved locally via "
            "scripts/fs_das_apids.py with exported session cookies."
        ),
    }
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"APID_MAP {out} ({len(results)} frames)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
