#!/usr/bin/env python3
"""
scripts/optimize_scan.py
Local image preprocessor for genealogy scan transcription (zero LLM/API calls).
Zero LLM/API calls. Runs locally with ImageMagick 7 (Lab-CLAHE + Deskew), PIL, and pdftoppm.

Features:
- Handles single images (JPG, PNG, WEBP, TIFF) or multi-page PDFs.
- RGB-safe Lab-CLAHE local contrast + gentle Unsharp Mask + non-invasive Deskew via ImageMagick 7 (with PIL fallback).
- Preserves ink colors (brown iron-gall vs. blue/red later annotations).
- Optional --split-halves (5% overlap) and --tiles N (--overlap 0.15) for dense registers.
- Outputs exact paths for reading tiles/pages, saving transcriptions, and BBox lines JSON.
"""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageEnhance, ImageOps

DEFAULT_DPI = 200
DEFAULT_MAX_DIM = 3200
DEFAULT_QUALITY = 90
DEFAULT_OVERLAP = 0.15
TEMP_WORK_DIR = Path("/tmp/slovak-genealogy/scanner_work")


def check_tool(name: str) -> bool:
    return shutil.which(name) is not None


def extract_pdf_pages(pdf_path: Path, output_dir: Path, dpi: int = DEFAULT_DPI) -> list[Path]:
    """Split a PDF into individual PNG pages using pdftoppm."""
    output_dir.mkdir(parents=True, exist_ok=True)
    prefix = output_dir / "raw_page"
    cmd = [
        "pdftoppm",
        "-png",
        "-r",
        str(dpi),
        str(pdf_path),
        str(prefix),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    return sorted(output_dir.glob("raw_page-*.png"))


def apply_unpaper(img_path: Path, output_path: Path) -> bool:
    """Optional unpaper deskewing (disabled by default to preserve headers/margins)."""
    if not check_tool("unpaper"):
        return False
    try:
        cmd = [
            "unpaper",
            "--overwrite",
            "--no-grayfilter",
            "--no-blackfilter",
            "--no-noisefilter",
            "--deskew-scan-direction",
            "all",
            str(img_path),
            str(output_path),
        ]
        res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return res.returncode == 0 and output_path.exists()
    except Exception:
        return False


def preprocess_with_pil(img: Image.Image, enhance: bool = True) -> Image.Image:
    """Fallback enhancement using PIL when ImageMagick is unavailable or disabled."""
    if img.mode != "RGB":
        img = img.convert("RGB")
    if enhance:
        img = ImageOps.autocontrast(img, cutoff=0.3)
        img = ImageEnhance.Sharpness(img).enhance(1.2)
        img = ImageEnhance.Contrast(img).enhance(1.1)
    return img


def preprocess_page_image(
    input_path: Path,
    out_dir: Path,
    page_idx: int,
    use_deskew: bool,
    use_clahe: bool,
) -> tuple[Image.Image, str]:
    """Preprocess page with ImageMagick (Lab-CLAHE + Deskew) preserving RGB ink colors."""
    if (use_deskew or use_clahe) and check_tool("magick"):
        tmp_png = out_dir / f"_magick_tmp_{page_idx:02d}.png"
        cmd = ["magick", str(input_path)]
        if use_deskew:
            cmd.extend(["-background", "white", "-deskew", "40%", "+repage"])
        if use_clahe:
            cmd.extend(
                [
                    "-colorspace",
                    "Lab",
                    "-channel",
                    "R",
                    "-clahe",
                    "25x25%+128+3",
                    "+channel",
                    "-colorspace",
                    "sRGB",
                    "-unsharp",
                    "0x1+0.8+0.02",
                ]
            )
        cmd.append(str(tmp_png))
        try:
            res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
            if res.returncode == 0 and tmp_png.exists():
                with Image.open(tmp_png) as loaded:
                    rgb = loaded.convert("RGB")
                return rgb, "magick"
        except Exception:
            pass
        finally:
            if tmp_png.exists():
                try:
                    tmp_png.unlink()
                except OSError:
                    pass

    with Image.open(input_path) as loaded:
        result = preprocess_with_pil(loaded, enhance=use_clahe)
        result.load()  # FIX 2026-11-25: force full decode while fp is open (lazy image returned after with-block → save() AssertionError on --no-clahe --no-deskew path)
        return result, "pil"


def save_resized_jpeg(
    img: Image.Image,
    output_path: Path,
    max_dim: int,
    quality: int,
    orig_size: tuple[int, int],
) -> dict:
    """Resize only if larger than max_dim and save as optimized RGB JPEG."""
    if img.mode != "RGB":
        img = img.convert("RGB")
    w, h = img.size
    if max(w, h) > max_dim:
        scale = max_dim / max(w, h)
        new_w = int(w * scale)
        new_h = int(h * scale)
        out_img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    else:
        new_w, new_h = w, h
        out_img = img

    output_path.parent.mkdir(parents=True, exist_ok=True)
    out_img.save(output_path, "JPEG", quality=quality, optimize=True)
    opt_size = output_path.stat().st_size

    return {
        "image_to_read": str(output_path),
        "orig_width": orig_size[0],
        "orig_height": orig_size[1],
        "opt_width": new_w,
        "opt_height": new_h,
        "opt_kb": round(opt_size / 1024, 1),
    }


def process_single_page(
    input_path: Path,
    out_dir: Path,
    page_idx: int,
    max_dim: int,
    quality: int,
    use_unpaper: bool,
    split_halves: bool,
    use_deskew: bool,
    use_clahe: bool,
    tiles: int,
    overlap: float,
) -> tuple[list[dict], str, str]:
    with Image.open(input_path) as raw_im:
        orig_size = raw_im.size

    work_input = input_path
    if use_unpaper and check_tool("unpaper"):
        unpaper_tmp = out_dir / f"unpaper_tmp_{page_idx:02d}.png"
        if apply_unpaper(input_path, unpaper_tmp):
            work_input = unpaper_tmp

    try:
        full_img, backend = preprocess_page_image(
            work_input,
            out_dir=out_dir,
            page_idx=page_idx,
            use_deskew=use_deskew,
            use_clahe=use_clahe,
        )
    finally:
        if work_input != input_path and work_input.exists():
            try:
                work_input.unlink()
            except OSError:
                pass

    full_w, full_h = full_img.size
    regions: list[tuple[str, tuple[int, int, int, int]]] = []
    is_split = bool(split_halves and full_w > full_h * 1.2)
    if is_split:
        mid = full_w // 2
        h_overlap = int(full_w * 0.05)
        regions.append(("left", (0, 0, min(full_w, mid + h_overlap), full_h)))
        regions.append(("right", (max(0, mid - h_overlap), 0, full_w, full_h)))
    else:
        regions.append(("full", (0, 0, full_w, full_h)))

    if tiles == 1 and not is_split:
        preprocessed_full_path = out_dir / f"page_{page_idx:02d}.jpg"
    else:
        preprocessed_full_path = out_dir / f"page_{page_idx:02d}_preprocessed.jpg"
        out_dir.mkdir(parents=True, exist_ok=True)
        full_img.save(preprocessed_full_path, "JPEG", quality=quality, optimize=True)

    results: list[dict] = []
    for part_name, (rx0, ry0, rx1, ry1) in regions:
        region_h = ry1 - ry0
        if tiles > 1:
            step = region_h / tiles
            pad = int(round(step * overlap))
            for t in range(tiles):
                ty0 = max(0, int(round(t * step)) - (pad if t > 0 else 0))
                ty1 = min(region_h, int(round((t + 1) * step)) + (pad if t < tiles - 1 else 0))
                abs_box = (rx0, ry0 + ty0, rx1, ry0 + ty1)
                crop_img = full_img.crop(abs_box)
                if is_split:
                    out_path = out_dir / f"page_{page_idx:02d}_{part_name}_tile_{t + 1:02d}.jpg"
                    part_label = f"{part_name}_tile_{t + 1:02d}"
                else:
                    out_path = out_dir / f"page_{page_idx:02d}_tile_{t + 1:02d}.jpg"
                    part_label = f"tile_{t + 1:02d}"
                meta = save_resized_jpeg(crop_img, out_path, max_dim, quality, orig_size)
                meta["part"] = part_label
                meta["tile_index"] = t + 1
                meta["tile_bbox_px"] = list(abs_box)
                meta["page_size_px"] = [full_w, full_h]
                meta["preprocessed_full_image"] = str(preprocessed_full_path)
                results.append(meta)
        else:
            abs_box = (rx0, ry0, rx1, ry1)
            if is_split:
                out_path = out_dir / f"page_{page_idx:02d}_{part_name}.jpg"
                crop_img = full_img.crop(abs_box)
            else:
                out_path = out_dir / f"page_{page_idx:02d}.jpg"
                crop_img = full_img
            meta = save_resized_jpeg(crop_img, out_path, max_dim, quality, orig_size)
            meta["part"] = part_name
            meta["tile_index"] = 1
            meta["tile_bbox_px"] = list(abs_box)
            meta["page_size_px"] = [full_w, full_h]
            meta["preprocessed_full_image"] = str(preprocessed_full_path)
            results.append(meta)

    return results, backend, str(preprocessed_full_path)


def main():
    parser = argparse.ArgumentParser(description="Optimize archive scan(s) for Vision LLM")
    parser.add_argument("input_path", type=Path, help="Path to image or PDF file")
    parser.add_argument("-o", "--output-dir", type=Path, default=None, help="Output directory")
    parser.add_argument(
        "--max-dim",
        type=int,
        default=DEFAULT_MAX_DIM,
        help=f"Max dimension in px (default {DEFAULT_MAX_DIM})",
    )
    parser.add_argument(
        "--quality", type=int, default=DEFAULT_QUALITY, help=f"JPEG quality (default {DEFAULT_QUALITY})"
    )
    parser.add_argument(
        "--dpi", type=int, default=DEFAULT_DPI, help=f"PDF extraction DPI (default {DEFAULT_DPI})"
    )
    parser.add_argument(
        "--use-unpaper", action="store_true", help="Enable unpaper deskewing (off by default)"
    )
    parser.add_argument(
        "--split-halves",
        action="store_true",
        help="Split wide 2-page spreads into left and right images (5%% overlap)",
    )
    parser.add_argument(
        "--no-clahe",
        action="store_true",
        help="Disable Lab-CLAHE + Unsharp Mask local contrast enhancement",
    )
    parser.add_argument(
        "--no-deskew", action="store_true", help="Disable ImageMagick -deskew 40%%"
    )
    parser.add_argument(
        "--tiles",
        type=int,
        default=1,
        help="Slice each page/half into N overlapping horizontal tiles (default 1)",
    )
    parser.add_argument(
        "--overlap",
        type=float,
        default=DEFAULT_OVERLAP,
        help=f"Vertical overlap fraction for --tiles (default {DEFAULT_OVERLAP})",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON output")

    args = parser.parse_args()

    if not args.input_path.exists():
        sys.stderr.write(f"Error: File {args.input_path} does not exist.\n")
        sys.exit(1)

    tiles = max(1, args.tiles)
    overlap = max(0.0, min(0.4, args.overlap))
    use_clahe = not args.no_clahe
    use_deskew = not args.no_deskew

    doc_stem = args.input_path.stem
    out_dir = args.output_dir or (TEMP_WORK_DIR / doc_stem)
    out_dir.mkdir(parents=True, exist_ok=True)

    is_pdf = args.input_path.suffix.lower() == ".pdf"
    if is_pdf:
        if not check_tool("pdftoppm"):
            sys.stderr.write("Error: 'pdftoppm' is not installed.\n")
            sys.exit(1)
        raw_pages = extract_pdf_pages(args.input_path, out_dir / "raw", dpi=args.dpi)
    else:
        raw_pages = [args.input_path]

    all_outputs = []
    backend_used = "pil"
    first_preprocessed_full = ""
    for idx, page_path in enumerate(raw_pages, start=1):
        items, backend_used, preprocessed_full = process_single_page(
            input_path=page_path,
            out_dir=out_dir,
            page_idx=idx,
            max_dim=args.max_dim,
            quality=args.quality,
            use_unpaper=args.use_unpaper,
            split_halves=args.split_halves,
            use_deskew=use_deskew,
            use_clahe=use_clahe,
            tiles=tiles,
            overlap=overlap,
        )
        if not first_preprocessed_full:
            first_preprocessed_full = preprocessed_full
        for item in items:
            item["page_number"] = idx
            item["transcription_file"] = str(out_dir / f"page_{idx:02d}_transcription.txt")
            item["lines_json_file"] = str(out_dir / f"page_{idx:02d}_lines.json")
            all_outputs.append(item)

    if is_pdf and (out_dir / "raw").exists():
        shutil.rmtree(out_dir / "raw", ignore_errors=True)

    summary = {
        "source_file": str(args.input_path),
        "work_dir": str(out_dir),
        "preprocessed_full_image": first_preprocessed_full,
        "preprocessing": {
            "deskew": use_deskew,
            "clahe": use_clahe,
            "backend": backend_used,
            "tiles": tiles,
            "overlap": overlap,
        },
        "total_images_to_read": len(all_outputs),
        "items": all_outputs,
    }

    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        print(f"Optimized ({backend_used}): {args.input_path.name} -> {out_dir}")
        for r in all_outputs:
            print(
                f"  - READ IMAGE: {r['image_to_read']} ({r['opt_width']}x{r['opt_height']}, {r['opt_kb']} KB)"
            )
            print(f"    WRITE TEXT: {r['transcription_file']}")
            print(f"    WRITE JSON: {r['lines_json_file']}")


if __name__ == "__main__":
    main()
