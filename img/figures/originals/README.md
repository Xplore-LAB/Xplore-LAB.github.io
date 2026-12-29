# 十篇论文原图与忠实重绘

解压后打开 [comparison.html](comparison.html)。点图放大，切换原图与重绘，也可以拖动滑块调整两层图稿的重叠程度。浏览器允许离线打开本地文件即可使用。论文链接需要联网。

每一组的 PNG 为按 300 dpi 渲染的原图，PDF 为保留页面对象的裁剪区域，带 `-redraw.svg` 的文件是右栏的可编辑图稿。图形、标签和连线可以分别选取，移动图形后需复核箭头端点。独立 SVG 内含展示字体，编辑软件替换字体后可能需要调整文字位置。

- InstructGPT、BERT、Transformer、GPT-3、DPO、Switch Transformer、CoT 的重绘使用矢量图元和文字。
- CLIP 保留五张小照片，DDPM 保留三个样例，ViT 保留两组图块照片。这些位图只占局部，文字、框线和箭头仍可编辑。
- GPT-3 的两幅 SuperGLUE 面板按 Figure 3.8 的印刷点位重建。读图存在误差，请回查原文获取精确数值。
- [manifest.json](manifest.json) 记录论文链接、图号、PDF 页码、原文件 SHA-256、裁剪坐标和逐图说明。裁剪坐标使用 PDF 点，原点在左上角，页码从 1 开始。不同版本的页码可能有差异。

## 维护与核对

在网站仓库中编辑 SVG 主档及清单后，运行以下命令，更新网页、离线页和下载包，再核对所有条目。Transformer 专页的主档在相邻的 `transformer-faithful` 目录，修改后将同一份 SVG 同步到 `transformer-redraw.svg`。

```bash
python3 scripts/build_reference_comparison.py
python3 scripts/build_reference_comparison.py --check
```

如需独立核对裁剪，安装 PyMuPDF，按清单的文件名准备对应版本的完整论文 PDF，在解压目录运行下方命令。在仓库中运行时给脚本名加上 `scripts/` 前缀。该脚本只读清单和论文，只导出原图 PNG 与裁剪 PDF，保留 SVG。

```bash
python3 extract_reference_originals.py --pdf-dir /path/to/pdfs --out ./crops
```

论文图像和衍生重绘保留出处，版权归相关权利人。复用请核对原出版物的许可。SVG 使用的开源字体保留相应的字体许可，Roboto Light 许可见包内 Roboto-LICENSE.txt。
