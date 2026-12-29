#!/usr/bin/env python3
"""Render the 11 standalone examples used directly by the Jekyll page and zip."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "img/figures"
DOWNLOAD = ROOT / "downloads/figures-templates/matplotlib-examples.zip"
SCRIPTS = sorted((ROOT / "scripts/figure-templates").glob("*.py"))
SCRIPTS.append(ROOT / "scripts/build_rl_scaling_grid.py")
NAMES = [s.stem for s in SCRIPTS[:-1]] + ["rl-scaling-grid", "rl-scaling-split"]
README = """科研绘图 · Matplotlib 示例
安装 Python 3、NumPy 和 Matplotlib（建议 3.8 或更新版本）。
在解压目录运行任意脚本，如 python grouped-scores.py。
图中数字用于说明画法。使用自己的数据时请重新检查坐标范围、分组、单位和标签。
箱线图展示固定种子的模拟样本。训练曲线的色带为固定宽度示意。
build_rl_scaling_grid.py 使用相同的示意输入，分别输出双轴和分行版本。
SVG 保留原生文字，请安装 DejaVu Sans 或调整字体。PDF 内嵌字体，PNG 为 300 dpi。
"""


def render():
    scratch = ROOT / ".tmp"
    scratch.mkdir(exist_ok=True)
    env = dict(os.environ, MPLBACKEND="Agg", SOURCE_DATE_EPOCH="978307200")
    with tempfile.TemporaryDirectory(dir=scratch) as tmp:
        folder = Path(tmp)
        for script in SCRIPTS:
            # Run a standalone copy, exactly as a reader would after extracting the zip.
            (folder / script.name).write_bytes(script.read_bytes())
            subprocess.run([sys.executable, script.name], cwd=folder, env=env, check=True)
        for name in NAMES:
            for ext in ("svg", "png", "pdf"):
                f = folder / (name + "." + ext)
                if ext == "svg":
                    # Matplotlib wraps path coordinates with whitespace before the newline.
                    (OUT / f.name).write_text("".join(line.rstrip() + "\n" for line in f.read_text().splitlines()))
                else:
                    (OUT / f.name).write_bytes(f.read_bytes())


def package(check=False):
    if len(SCRIPTS) != 11:
        raise ValueError("Expected 11 standalone templates")
    files = {script.name: script.read_bytes() for script in SCRIPTS}
    files["README.txt"] = README.encode()
    for name in NAMES:
        svg = ET.parse(OUT / (name + ".svg"))
        ns = "{http://www.w3.org/2000/svg}"
        if svg.find(".//" + ns + "text") is None or svg.find(".//" + ns + "image") is not None:
            raise ValueError(f"Expected editable vector labels and geometry in {name}")
        for ext in ("png", "svg", "pdf"):
            key = name + "." + ext
            files[key] = (OUT / key).read_bytes()
    if not check:
        DOWNLOAD.parent.mkdir(parents=True, exist_ok=True)
        with ZipFile(DOWNLOAD, "w") as package:
            for key, payload in sorted(files.items()):
                info = ZipInfo(key)
                info.external_attr = 0o100644 << 16
                package.writestr(info, payload, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(DOWNLOAD) as package:
        if sorted(package.namelist()) != sorted(files):
            raise ValueError("Unexpected template archive contents")
        for key, payload in files.items():
            if package.read(key) != payload:
                raise ValueError(f"Stale download for {key}")
    print("Verified 11 sources, 12 editable SVGs and all", len(files), "archive entries.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check masters and archive without rendering")
    args = parser.parse_args()
    if not args.check:
        render()
    package(args.check)
