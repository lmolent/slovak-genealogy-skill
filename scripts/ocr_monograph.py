#!/usr/bin/env python3
"""OCR skenovanej monografie (PDF bez textovej vrstvy) → Markdown so značkami strán.

Určené pre lokálne monografie/kroniky (nie rukopisy — tie idú cez HTR prepis podľa references/htr-prepis.md).
PDF sa rasterizuje cez pdftoppm, OCR beží cez tesseract (jazyk `slk` pre slovenčinu).
Použitie:
    python3 scripts/ocr_monograph.py VSTUP.pdf VYSTUP.md [--lang slk] [--workers 2] [--dpi 200]

Pozn.: kniha napísaná nie historikmi → výstup je ZDROJ NA PREVERENIE, nie autorita.
"""
import sys, os, subprocess, tempfile, shutil, argparse
from concurrent.futures import ThreadPoolExecutor


def render_all(pdf: str, tmpdir: str, dpi: int):
    """Rasterizuje všetky strany PDF na JPEG (pdftoppm), vráti [(strana, cesta), ...]."""
    prefix = os.path.join(tmpdir, "pg")
    subprocess.run(
        ["pdftoppm", "-r", str(dpi), "-jpeg", "-jpegopt", "quality=82", pdf, prefix],
        check=True,
    )
    files = sorted(f for f in os.listdir(tmpdir) if f.startswith("pg-") and f.endswith(".jpg"))
    return [(i + 1, os.path.join(tmpdir, f)) for i, f in enumerate(files)]


def ocr_one(args):
    pno, img, lang = args
    r = subprocess.run(["tesseract", img, "stdout", "-l", lang], capture_output=True, text=True)
    return pno, r.stdout.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("out")
    ap.add_argument("--lang", default="slk")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--dpi", type=int, default=200)
    a = ap.parse_args()

    tmp = tempfile.mkdtemp(prefix="ocrmono_")
    try:
        pages = render_all(a.pdf, tmp, a.dpi)
        n = len(pages)
        print(f"rendered {n} strán pri {a.dpi} DPI; OCR ({a.workers} workerov, jazyk {a.lang})…", file=sys.stderr)
        tasks = [(p, img, a.lang) for p, img in pages]
        with open(a.out, "w", encoding="utf-8") as out:
            out.write(f"# OCR monografie: {os.path.basename(a.pdf)}\n\n")
            out.write(f"> ⚠️ Zdroj na preverenie — kniha nebola napísaná historikmi. "
                      f"Strán: {n} | OCR: tesseract (`{a.lang}`), {a.dpi} DPI.\n")
            with ThreadPoolExecutor(max_workers=a.workers) as ex:
                for pno, text in ex.map(ocr_one, tasks):
                    out.write(f"\n<!-- str. {pno} -->\n\n{text}\n")
        print(f"✅ {a.out} ({n} strán)")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()