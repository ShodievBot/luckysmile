#!/usr/bin/env python3
"""Turns original photos from ~/lucky-smile/фото-для-сайта/ into web-ready WebP for the site.

For every JPG/JPEG/PNG/HEIC/WEBP in the category folders:
  - fixes rotation (EXIF orientation), strips EXIF/GPS and all other metadata
  - makes two WebP sizes: max 1600 px and max 800 px (portraits in 5-врачи-и-команда: 700 px)
  - writes img/gallery/<category>/<name>-1600.webp / -800.webp
  - records them in _content/gallery.json (used by _build.py for the gallery)
Originals are never modified. Already converted photos are skipped.

Run:  python3 _photos.py && python3 _build.py
Needs ImageMagick (`magick`).
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
INBOX = HERE.parent / "фото-для-сайта"
OUT = HERE / "img" / "gallery"
INDEX = HERE / "_content" / "gallery.json"
EXTS = {".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp"}

# inbox folder -> category id used on the site
CATEGORIES = {
    "1-экстерьер": "exterior",
    "2-ресепшн-и-холл": "reception",
    "3-кабинеты": "rooms",
    "4-оборудование": "equipment",
    "5-врачи-и-команда": "team",
    "6-другое": "other",
}


def run(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True).stdout.strip()


def size(path):
    w, h = run("magick", "identify", "-format", "%w %h", str(path)).split()
    return int(w), int(h)


def convert(src, dest, max_px):
    # -auto-orient applies EXIF rotation, -strip removes EXIF/GPS/ICC comments, ">" = only shrink
    run("magick", str(src), "-auto-orient", "-resize", f"{max_px}x{max_px}>", "-strip",
        "-quality", "80", "-define", "webp:method=6", str(dest))


def main():
    if not shutil.which("magick"):
        sys.exit("ImageMagick not found: brew install imagemagick")
    entries = json.loads(INDEX.read_text()) if INDEX.exists() else []
    known = {e["source"] for e in entries}
    added = 0
    for folder, cat in CATEGORIES.items():
        src_dir = INBOX / folder
        if not src_dir.is_dir():
            continue
        (OUT / cat).mkdir(parents=True, exist_ok=True)
        files = sorted(p for p in src_dir.iterdir() if p.suffix.lower() in EXTS and not p.name.startswith("."))
        for src in files:
            rel_src = f"{folder}/{src.name}"
            if rel_src in known:
                continue
            n = sum(1 for e in entries if e["category"] == cat) + 1
            name = f"{cat}-{n:02d}"
            big = 700 if cat == "team" else 1600
            convert(src, OUT / cat / f"{name}-1600.webp", big)
            convert(src, OUT / cat / f"{name}-800.webp", min(big, 800))
            w, h = size(OUT / cat / f"{name}-1600.webp")
            kb = (OUT / cat / f"{name}-1600.webp").stat().st_size // 1024
            entries.append({"category": cat, "name": name, "source": rel_src, "w": w, "h": h})
            known.add(rel_src)
            added += 1
            print(f"{rel_src} -> img/gallery/{cat}/{name}-1600.webp ({w}x{h}, {kb} KB)")
    INDEX.write_text(json.dumps(entries, ensure_ascii=False, indent=2))
    print(f"added {added} photo(s), total {len(entries)}")


if __name__ == "__main__":
    main()
