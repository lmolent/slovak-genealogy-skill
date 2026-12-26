#!/usr/bin/env python3
"""
scripts/verify_downloads.py
Integrity and anti-stuck verification for downloaded archive scans.

Detects viewer rendering glitches (e.g. FamilySearch stale canvas bug)
by comparing MD5 checksums of consecutive downloaded frames.
"""

import sys
import os
import re
import glob
import hashlib
from pathlib import Path


def calculate_md5(file_path: Path) -> str:
    h = hashlib.md5()
    with open(file_path, "rb") as f:
        while chunk := f.read(8192):
            h.update(chunk)
    return h.hexdigest()


def check_sequence_continuity(filenames):
    """
    Detect gaps in numbered image sequences (e.g. d296, d297, d300 -> missing 298, 299).
    Looks for patterns like _d(\\d+), _img(\\d+), page_(\\d+), or trailing numbers.
    """
    num_map = []
    for name in filenames:
        match = re.search(r'(?:[_\-]d|[_\-]img|page|[_\-])(\d+)(?:\.[a-zA-Z0-9]+)?$', name, re.IGNORECASE)
        if match:
            num = int(match.group(1))
            num_map.append((num, name))
    
    if len(num_map) < 3:
        return []

    num_map.sort(key=lambda x: x[0])
    missing = []
    for i in range(len(num_map) - 1):
        curr_num, curr_name = num_map[i]
        next_num, next_name = num_map[i + 1]
        if next_num > curr_num + 1:
            for m in range(curr_num + 1, next_num):
                missing.append((m, curr_name, next_name))
    return missing


def main():
    target_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("downloads")
    
    if not target_dir.exists():
        print(f"Directory {target_dir} does not exist.", file=sys.stderr)
        sys.exit(1)

    # Collect files in target_dir and subdirectories
    image_files = sorted([
        f for f in target_dir.rglob("*")
        if f.is_file() and f.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
    ])

    if not image_files:
        print(f"No image files found in {target_dir}.")
        sys.exit(0)

    print(f"Verifying {len(image_files)} image(s) in {target_dir}...")

    seen_hashes = {}
    duplicates = []
    too_small = []
    prev_hash = None
    prev_file = None

    for img in image_files:
        size_kb = img.stat().st_size / 1024
        if size_kb < 50:
            too_small.append((img.name, size_kb, str(img)))

        md5 = calculate_md5(img)
        if md5 in seen_hashes:
            duplicates.append((img.name, seen_hashes[md5].name, md5, str(img)))
        seen_hashes[md5] = img

        if prev_hash and prev_hash == md5:
            print(f"⚠️ CONSECUTIVE DUPLICATE DETECTED: {img.name} == {prev_file.name} (MD5: {md5})")
        
        prev_hash = md5
        prev_file = img

    # Check sequence continuity
    missing_sequence = check_sequence_continuity([f.name for f in image_files])

    print(f"\n--- Ingestion Verification Summary ---")
    print(f"Directory checked: {target_dir}")
    print(f"Total images checked: {len(image_files)}")
    print(f"Unique images: {len(seen_hashes)}")
    print(f"Duplicate images: {len(duplicates)}")
    print(f"Suspiciously small images (<50 KB): {len(too_small)}")
    if missing_sequence:
        print(f"Missing sequence frames: {len(missing_sequence)}")

    has_errors = False
    if duplicates:
        print("\n[!] The following files have identical content (potential stale viewer render):")
        for dup, orig, md5, path in duplicates:
            print(f" - {dup} is identical to {orig} (MD5: {md5}) [{path}]")
        has_errors = True

    if too_small:
        print("\n[!] The following files are suspiciously small (blank / failed capture):")
        for f, sz, path in too_small:
            print(f" - {f}: {sz:.1f} KB [{path}]")
        has_errors = True

    if missing_sequence:
        print("\n[!] Potential gaps in sequence numbers detected:")
        for missing_num, prev_f, next_f in missing_sequence:
            print(f" - Missing #{missing_num} between {prev_f} and {next_f}")
        # Note: sequence gaps are warnings (could be non-consecutive selection)
        print(" (Verify if sequence gaps are intentional or represent missed frames)")

    if has_errors:
        print("\n❌ Action required: Delete flawed captures and re-fetch them before handing over to @plan.")
        sys.exit(2)
    else:
        print("\n✅ All scanned images are unique and valid. Ready for @plan batching.")
        sys.exit(0)


if __name__ == "__main__":
    main()
