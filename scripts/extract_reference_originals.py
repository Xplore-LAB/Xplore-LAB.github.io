#!/usr/bin/env python3
"""Render the reviewed PNG/PDF regions only. Never overwrite the editable SVGs.

Requires PyMuPDF. The manifest identifies the exact papers by SHA-256.
Run from the site or unpacked collection with --pdf-dir /path/to/pdfs.
"""
import argparse
import hashlib
import json
from pathlib import Path

import pymupdf as fitz

HERE = Path(__file__).resolve().parent
ORIGINALS = HERE if (HERE / "manifest.json").is_file() else HERE.parent / "img/figures/originals"


def build(pdf_dir, out=ORIGINALS):
    rows = json.loads((ORIGINALS / "manifest.json").read_text(encoding="utf-8"))
    # Check all inputs before replacing any crop. Page numbers and bounds depend on the edition.
    for row in rows:
        source = pdf_dir / row["pdf"]
        if source.resolve() == (out / row["pdf"]).resolve():
            raise ValueError("Keep full papers separate from the cropped output.")
        if hashlib.sha256(source.read_bytes()).hexdigest() != row["source_pdf_sha256"]:
            raise ValueError(f"Different PDF edition for {source.name}. Check manifest.json.")
    out.mkdir(parents=True, exist_ok=True)
    for row in rows:
        with fitz.open(pdf_dir / row["pdf"]) as source, fitz.open() as region:
            index = row["pdf_page"] - 1
            clip = fitz.Rect(row["crop_pdf_points"])
            pixmap = source[index].get_pixmap(clip=clip, dpi=row["dpi"], alpha=False)
            if (pixmap.width, pixmap.height) != (row["width"], row["height"]):
                raise ValueError(f"Canvas mismatch for {row['slug']}")
            pixmap.save(out / row["png"])
            page = region.new_page(width=clip.width, height=clip.height)
            page.show_pdf_page(page.rect, source, index, clip=clip)
            region.set_metadata({
                "title": f"{row['title']} — Figure {row['figure']}",
                "subject": "Unmodified figure region extracted from source PDF",
                "author": "Original paper authors",
                "keywords": row["arxiv_id"],
            })
            region.save(out / row["pdf"], garbage=4, deflate=True)
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf-dir", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=ORIGINALS, help="Directory for the ten PNG/PDF pairs")
    args = parser.parse_args()
    print("Extracted", len(build(args.pdf_dir, args.out)), "reference regions. SVG masters unchanged.")
