#!/usr/bin/env python3
"""
scripts/htr_tiebreak_crops.py
Deterministic Pass-2 cropper for a verification pass.
Reads page_XX_lines.json produced by a transcription pass, selects uncertain lines
(confidence < min_confidence or containing '?' / '[nečitateľné]'),
crops tight line bands with padding, and outputs JSON for the verification pass.
"""

import argparse
import json
import re
import sys
from pathlib import Path
from PIL import Image

# INTENTIONALLY NO HARDCODED SURNAME LIST: target surnames (if any) are
# supplied by the caller via --hit-re. By default only low-confidence /
# uncertain lines are cropped. Shipping a surname list here would leak a
# specific family's research targets into a public skill.
DEFAULT_HIT_RE = re.compile(r"\A(?!.*)\Z")  # never matches



def parse_lines_payload(payload) -> tuple[list[dict], str | None, str | None]:
    """Normalize dict or list-of-tiles JSON into flat line entries with image & offset metadata."""
    flat: list[dict] = []
    default_image = None
    default_space = None

    if isinstance(payload, dict):
        default_image = payload.get("preprocessed_full_image") or payload.get("image_to_read") or payload.get("source_file")
        default_space = payload.get("bbox_space")
        for line in payload.get("lines", []):
            if isinstance(line, dict):
                entry = dict(line)
                entry.setdefault("_image", entry.get("tile_image") or entry.get("image_to_read") or default_image)
                entry.setdefault("_space", entry.get("bbox_space") or default_space)
                flat.append(entry)
    elif isinstance(payload, list):
        for tile_obj in payload:
            if not isinstance(tile_obj, dict):
                continue
            tile_img = tile_obj.get("image_to_read") or tile_obj.get("preprocessed_full_image")
            tile_space = tile_obj.get("bbox_space")
            tile_offset = tile_obj.get("tile_bbox_px")
            for line in tile_obj.get("lines", []):
                if isinstance(line, dict):
                    entry = dict(line)
                    entry.setdefault("_image", entry.get("tile_image") or entry.get("image_to_read") or tile_img)
                    entry.setdefault("_space", entry.get("bbox_space") or tile_space)
                    if "_tile_bbox_px" not in entry and isinstance(tile_offset, list) and len(tile_offset) == 4:
                        entry["_tile_bbox_px"] = tile_offset
                    flat.append(entry)
    return flat, default_image, default_space


def is_uncertain(line: dict, min_confidence: int) -> bool:
    text = str(line.get("text", ""))
    conf = line.get("confidence", 5)
    try:
        conf_val = float(conf)
    except (TypeError, ValueError):
        conf_val = 0.0
    return conf_val < min_confidence or "?" in text or "[nečitateľné]" in text.lower()


def main() -> None:
    parser = argparse.ArgumentParser(description="Crop low-confidence HTR lines for Pass 2 verification")
    parser.add_argument("lines_json", type=Path, help="Path to page_XX_lines.json")
    parser.add_argument("--image", type=Path, default=None, help="Override image path for cropping")
    parser.add_argument("--max-crops", type=int, default=4, help="Max crops to generate (default 4)")
    parser.add_argument("--min-confidence", type=int, default=4, help="Select lines with confidence < N (default 4)")
    parser.add_argument(
        "--only-near-hits",
        action="store_true",
        help="Keep uncertain lines only if the line or its immediate neighbor matches target/related surnames",
    )
    parser.add_argument("--keywords", default="", help="Comma-separated extra keywords for --only-near-hits")
    parser.add_argument(
        "--rows",
        default="",
        help="Comma-separated row_id values to force-include regardless of confidence "
        "(e.g. disputed lines where two HTR passes on duplicate frames disagree)",
    )
    args = parser.parse_args()

    if not args.lines_json.exists():
        sys.stderr.write(f"Error: {args.lines_json} does not exist.\n")
        sys.exit(1)

    try:
        payload = json.loads(args.lines_json.read_text(encoding="utf-8"))
    except Exception as exc:
        sys.stderr.write(f"Error parsing {args.lines_json}: {exc}\n")
        sys.exit(1)

    lines, default_image, _ = parse_lines_payload(payload)

    extra_terms = [k.strip() for k in args.keywords.split(",") if k.strip()]
    extra_re = re.compile("|".join(re.escape(k) for k in extra_terms), re.IGNORECASE) if extra_terms else None

    def matches_hit(idx: int) -> bool:
        for j in (idx - 1, idx, idx + 1):
            if 0 <= j < len(lines):
                txt = str(lines[j].get("text", ""))
                if DEFAULT_HIT_RE.search(txt) or (extra_re and extra_re.search(txt)):
                    return True
        return False

    forced_rows = {r.strip() for r in args.rows.split(",") if r.strip()}

    # Forced rows (explicit --rows) get crop priority over uncertain lines,
    # because the max-crops quota (model image limit) would otherwise be
    # filled by lower-confidence lines before reaching the disputed one.
    forced_indices: list[int] = []
    uncertain_indices: list[int] = []
    for idx, line in enumerate(lines):
        row_id = str(line.get("row_id", idx + 1))
        if row_id in forced_rows:
            forced_indices.append(idx)
            continue
        if not is_uncertain(line, args.min_confidence):
            continue
        if args.only_near_hits and not matches_hit(idx):
            continue
        uncertain_indices.append(idx)

    selected_indices = forced_indices + uncertain_indices

    if forced_rows:
        found = {str(line.get("row_id", i + 1)) for i, line in enumerate(lines)}
        missing = sorted(forced_rows - found)
        if missing:
            sys.stderr.write(f"Warning: --rows not found in lines.json: {', '.join(missing)}\n")

    tiebreak_dir = args.lines_json.parent / "tiebreak"
    crops: list[dict] = []
    image_cache: dict[str, Image.Image] = {}

    try:
        for idx in selected_indices:
            if len(crops) >= max(0, args.max_crops):
                break
            line = lines[idx]
            bbox = line.get("bbox")
            if not isinstance(bbox, list) or len(bbox) != 4:
                sys.stderr.write(f"Warning: Skipping line {idx} with malformed bbox: {bbox!r}\n")
                continue
            try:
                bx1, by1, bx2, by2 = [float(v) for v in bbox]
            except (TypeError, ValueError):
                sys.stderr.write(f"Warning: Skipping line {idx} with non-numeric bbox: {bbox!r}\n")
                continue

            # Per-line tile_image: bboxy sú v norm1000 priestore TILE obrázka
            # (nový scanner layout; ověřené 2026-12-12 na P138/P140 — bez tohto
            # fallbacku sa bboxy škálujecelou stránou a crop skončí 2 riadky nad cielom).
            tile_src = None
            _ti = line.get("tile_image")
            if _ti and not args.image and max(bx1, by1, bx2, by2) <= 1000.0:
                _tp = Path(str(_ti))
                if _tp.exists():
                    tile_src = _tp
            if tile_src:
                img_path_str = str(tile_src)
            elif args.image:
                img_path_str = str(args.image)
            else:
                img_path_str = str(line.get("_image") or default_image or "")
            if not img_path_str:
                sys.stderr.write(f"Warning: Skipping line {idx} — no image path available.\n")
                continue
            img_path = Path(img_path_str)
            if not img_path.exists():
                sys.stderr.write(f"Warning: Skipping line {idx} — image not found: {img_path}\n")
                continue

            if str(img_path) not in image_cache:
                image_cache[str(img_path)] = Image.open(img_path).convert("RGB")
            im = image_cache[str(img_path)]
            img_w, img_h = im.size

            space = line.get("_space")
            is_norm = space == "norm1000" or (
                space is None and max(bx1, by1, bx2, by2) <= 1000.0 and max(img_w, img_h) > 1050
            )
            if is_norm and max(bx1, by1, bx2, by2) > 1000.0:
                # bbox_space claims norm1000 but values exceed 1000 -> actually pixel space (scanner bug, e.g. m_43)
                sys.stderr.write(
                    f"Warning: line {line.get('row_id', '?')}: bbox_space=norm1000 but bbox "
                    f"[{bx1},{by1},{bx2},{by2}] exceeds 1000 -> treating as pixel space\n"
                )
                is_norm = False
            if is_norm:
                px1 = bx1 * img_w / 1000.0
                py1 = by1 * img_h / 1000.0
                px2 = bx2 * img_w / 1000.0
                py2 = by2 * img_h / 1000.0
            else:
                px1, py1, px2, py2 = bx1, by1, bx2, by2

            # If coords were relative to a tile while cropping against full preprocessed image
            if (
                not args.image
                and line.get("_tile_bbox_px")
                and str(img_path) == str(default_image)
                and not is_norm
            ):
                tx0, ty0, _, _ = line["_tile_bbox_px"]
                px1 += tx0
                px2 += tx0
                py1 += ty0
                py2 += ty0

            x1, x2 = min(px1, px2), max(px1, px2)
            y1, y2 = min(py1, py2), max(py1, py2)
            bw = max(1.0, x2 - x1)
            bh = max(1.0, y2 - y1)

            pad_x = max(16.0, bw * 0.05)
            pad_y = max(12.0, bh * 0.20)
            cx1 = max(0, int(round(x1 - pad_x)))
            cy1 = max(0, int(round(y1 - pad_y)))
            cx2 = min(img_w, int(round(x2 + pad_x)))
            cy2 = min(img_h, int(round(y2 + pad_y)))
            if cx2 <= cx1 or cy2 <= cy1:
                sys.stderr.write(
                    f"Warning: line {line.get('row_id', '?')} crop region out of image bounds "
                    f"(bbox=[{bx1},{by1},{bx2},{by2}], space={space}, image={img_w}x{img_h}) — skipped\n"
                )
                continue

            crop_img = im.crop((cx1, cy1, cx2, cy2))
            cw, ch = crop_img.size
            if ch < 96:
                scale = 96.0 / ch
                crop_img = crop_img.resize(
                    (max(1, int(round(cw * scale))), 96), Image.Resampling.LANCZOS
                )

            tiebreak_dir.mkdir(parents=True, exist_ok=True)
            crop_idx = len(crops) + 1
            crop_file = tiebreak_dir / f"crop_{crop_idx:02d}.jpg"
            crop_img.save(crop_file, "JPEG", quality=92, optimize=True)

            crops.append(
                {
                    "crop_index": crop_idx,
                    "crop_file": str(crop_file),
                    "row_id": str(line.get("row_id", idx + 1)),
                    "hypothesis_text": str(line.get("text", "")),
                    "language": str(line.get("language", "")),
                    "confidence": line.get("confidence"),
                    "bbox": [round(bx1, 1), round(by1, 1), round(bx2, 1), round(by2, 1)],
                }
            )
    finally:
        for im in image_cache.values():
            im.close()

    output = {
        "lines_json": str(args.lines_json),
        "total_lines": len(lines),
        "uncertain_found": len(selected_indices),
        "crops": crops,
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
