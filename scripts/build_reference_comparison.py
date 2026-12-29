#!/usr/bin/env python3
"""Build or check the paper cards, the offline reader and their two downloads.

The SVG files are the editable masters. Never recover one by scraping page HTML.
"""
import argparse
import hashlib
import json
from html import escape
from pathlib import Path
from textwrap import indent
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

SITE = Path(__file__).resolve().parents[1]
FIG = SITE / "img/figures/originals"
P3 = FIG.parent / "transformer-faithful"
DOWNLOADS = SITE / "downloads/figures-originals"
NS = "{http://www.w3.org/2000/svg}"


def validate(row):
    slug = row["slug"]
    for key, suffix in (("redraw", "-redraw.svg"), ("png", ".png"), ("pdf", ".pdf")):
        if row[key] != slug + suffix or not (FIG / row[key]).is_file():
            raise ValueError(f"{slug}: missing or mismatched {key}")
    root = ET.parse(FIG / row["redraw"]).getroot()
    if root.get("viewBox") != f'0 0 {row["width"]} {row["height"]}':
        raise ValueError(f"{slug}: original and redraw must use the same canvas")
    if root.find(f".//{NS}text") is None or root.find(f".//{NS}path") is None:
        raise ValueError(f"{slug}: expected editable text and paths")
    ids = [x.get("id") for x in root.iter() if x.get("id")]
    if len(set(ids)) != len(ids):
        raise ValueError(f"{slug}: duplicate SVG id")
    images = list(root.iter(NS + "image"))
    if len(images) != row["raster_details"]:
        raise ValueError(f"{slug}: unexpected bitmap count")
    for image in images:
        data = image.get("{http://www.w3.org/1999/xlink}href", "")
        if (not data.startswith("data:image/png;base64,") or
                float(image.get("width")) * float(image.get("height")) >
                row["width"] * row["height"] * 0.1):
            raise ValueError(f"{slug}: expected a small, self-contained image detail")
    if slug == "transformer":
        if (P3 / "transformer-faithful.svg").read_bytes() != (FIG / row["redraw"]).read_bytes():
            raise ValueError("P3: copy the reviewed Transformer master into the collection")
        if any(x.get("d") == "M645 753 V678" for x in root.iter(NS + "path")):
            raise ValueError("P3: extra bridge between query and key/value inputs")
    if slug == "gpt3":
        traces = list(root.iter(NS + "polyline"))
        if len(traces) != 4 or any(len(x.get("points").split()) != 8 for x in traces):
            raise ValueError("P7: expected four curves with eight markers each")


def reading(text):
    return (escape(text).replace("x_{t−1}", "x<sub>t−1</sub>").replace("x_t", "x<sub>t</sub>")
            .replace("x_T", "x<sub>T</sub>").replace("pθ", "p<sub>θ</sub>"))


def body(row, offline=False):
    base = "" if offline else "/img/figures/originals/"
    slug = row["slug"]
    title = escape(row["title"])
    num, page = row["figure"], row["pdf_page"]
    png, pdf, svg = (base + row[key] for key in ("png", "pdf", "redraw"))
    if not offline:
        digest = hashlib.sha256((FIG / row["redraw"]).read_bytes()).hexdigest()
        svg += "?v=" + digest[:10]
    extra = ""
    if slug == "transformer" and not offline:
        extra = """
  <a href="/img/figures/transformer-faithful/comparison.html">Transformer 专页</a>
  <a href="/img/figures/transformer-faithful/transformer-faithful.pdf" download>重绘 PDF</a>
  <a href="/img/figures/transformer-faithful/transformer-faithful.png" download>重绘 PNG</a>
  <a href="/downloads/figures-originals/transformer-faithful.zip" download>完整源文件包</a>"""
    tips = "\n".join(f"  <li>{reading(tip)}</li>" for tip in row["reading"])
    venue = escape(row["heading"].split("（")[-1].rstrip("）"))
    source = "" if offline else f'\n<p class="footnote">{venue} · Figure {num} · PDF 第 {page} 页</p>'
    size = f'width="{row["width"]}" height="{row["height"]}" loading="lazy"'
    return f"""<p class="why">{reading(row['introduction'])}</p>
<div class="paper-compare" data-title="{title} · Figure {num}">
  <figure>
    <figcaption>论文原图 <span>Figure {num} · PDF 第 {page} 页</span></figcaption>
    <a href="{png}" target="_blank" rel="noopener">
      <img src="{png}" alt="{title} 论文原图 Figure {num}" {size}>
    </a>
  </figure>
  <figure>
    <figcaption>忠实重绘 <span>可编辑 SVG</span></figcaption>
    <a href="{svg}" target="_blank" rel="noopener">
      <img src="{svg}" alt="{title} 忠实重绘 · {escape(row['topic'])}" {size}>
    </a>
  </figure>
</div>
<p class="paper-provenance">
  <a class="redraw-download" href="{svg}" download="{row['redraw']}">下载重绘 SVG</a>
  <a href="{png}" download>原图 PNG</a>
  <a href="{pdf}" download>裁剪 PDF</a>
  <a href="{escape(row['source_url'])}#page={page}" target="_blank" rel="noopener">论文第 {page} 页</a>{extra}
</p>{source}
<p class="paper-difference">{reading(row['comparison_note'])}</p>
<ol class="tips">
{tips}
</ol>"""


def replace_section(html, name, markup):
    start, end = f"<!-- BEGIN paper {name} -->", f"<!-- END paper {name} -->"
    if html.count(start) != 1 or html.count(end) != 1:
        raise ValueError(f"missing or duplicate {name} marker")
    before, rest = html.split(start)
    _, after = rest.split(end)
    space = before.rsplit("\n", 1)[-1]
    return before + start + "\n" + indent(markup, space) + "\n" + space + end + after


def render(rows):
    index, cards, links, offline = [], [], [], []
    for row in rows:
        case, key = row["case"], row["case"].lower()
        title, heading, topic = (escape(row[x]) for x in ("title", "heading", "topic"))
        index.append(f'<a class="case-card" href="#c-{key}"><span class="fnum">{case}</span>'
                     f'<span class="title">{title} {topic}</span></a>')
        cards.append(f"""<details id="c-{key}" class="fig-card" data-name="{title}" data-topic="{topic}" data-tags="{case} {heading}" open>
  <summary><h3><span class="fnum">{case}</span>{heading} · {topic}</h3><span class="chev" aria-hidden="true">›</span></summary>
  <div class="card-body">
{indent(body(row), '    ')}
  </div>
</details>""")
        links.append(f'<a href="#{row["slug"]}">{title}</a>')
        offline.append(f"""<section id="{row['slug']}">
  <h2>{case} · {heading} · {topic}</h2>
{indent(body(row, offline=True), '  ')}
</section>""")
    html = (SITE / "figures.html").read_text(encoding="utf8")
    html = replace_section(html, "index", "\n".join(index))
    html = replace_section(html, "comparisons", "\n\n".join(cards))
    reader = """<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>十篇论文原图与忠实重绘 · Xplore-LAB</title>
  <link rel="stylesheet" href="comparison.css">
  <script defer src="comparison.js"></script>
</head>
<body class="paper-reader">
<h1>论文原图与忠实重绘</h1>
<p>左图裁自论文 PDF，右图为可编辑 SVG。点图放大，拖动滑块核对文字、色块和连线。局部字体、图标和曲线位置可能有细微差异。</p>
<nav class="index" aria-label="十篇论文">""" + "\n".join(links) + """</nav>
<main>
""" + "\n".join(offline) + """
</main>
<footer>原图与衍生图保留论文出处，版权归相关权利人。<a href="manifest.json">查看来源与裁剪记录</a></footer>
</body>
</html>
"""
    return html, reader


def archive(name, files, check):
    destination = DOWNLOADS / name
    if not check:
        destination.parent.mkdir(parents=True, exist_ok=True)
        with ZipFile(destination, "w") as package:
            for filename, data in sorted(files.items()):
                info = ZipInfo(filename)
                info.external_attr = 0o100644 << 16
                package.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(destination) as package:
        if sorted(package.namelist()) != sorted(files):
            raise ValueError(f"{name}: unexpected archive entries")
        for filename, data in files.items():
            if package.read(filename) != data:
                raise ValueError(f"{name}: stale {filename}")


def build(check=False):
    rows = json.loads((FIG / "manifest.json").read_text(encoding="utf8"))
    if [r["case"] for r in rows] != [f"P{i}" for i in range(1, 11)] or len({r["slug"] for r in rows}) != 10:
        raise ValueError("expected ten unique cases P1 through P10")
    for row in rows:
        validate(row)
    html, reader = render(rows)
    for file, markup in [(SITE / "figures.html", html), (FIG / "comparison.html", reader)]:
        if check and file.read_bytes() != markup.encode():
            raise ValueError(f"stale {file.name}")
        if not check:
            file.write_bytes(markup.encode())
    names = ["README.md", "manifest.json", "comparison.html", "comparison.css", "comparison.js"]
    names.extend(row[key] for row in rows for key in ("png", "pdf", "redraw"))
    files = {name: (FIG / name).read_bytes() for name in names}
    files["extract_reference_originals.py"] = (SITE / "scripts/extract_reference_originals.py").read_bytes()
    files["Roboto-LICENSE.txt"] = (P3 / "Roboto-LICENSE.txt").read_bytes()
    archive("paper-originals-comparison.zip", files, check)
    p3_files = [P3 / n for n in ("README.md", "comparison.html", "Roboto-Light.ttf", "Roboto-LICENSE.txt",
                                 "provenance.json", "verification.json", "transformer-faithful.pdf",
                                 "transformer-faithful.png", "transformer-faithful.svg")]
    p3_files += [FIG / "transformer.png", FIG / "transformer.pdf", SITE / "scripts/build_transformer_faithful.py"]
    dedicated = {path.relative_to(SITE).as_posix(): path.read_bytes() for path in p3_files}
    dedicated["README.txt"] = b"Open img/figures/transformer-faithful/comparison.html to compare the original figure and the editable reconstruction. Full notes: img/figures/transformer-faithful/README.md"
    archive("transformer-faithful.zip", dedicated, check)
    print(f"Verified {len(rows)} pairs, two readers and {len(files)} + {len(dedicated)} bundled files.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without writing")
    build(parser.parse_args().check)
