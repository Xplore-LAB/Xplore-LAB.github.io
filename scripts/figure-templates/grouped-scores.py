# Illustrative example. Replace the inputs before using it in a paper.
import numpy as np
import matplotlib.pyplot as plt

metrics = ["Accuracy", "Coverage", "Integrity", "Executability"]
scores = {
    "OKC-SFT": [92, 74, 99.8, 98],
    "QA-SFT":  [85, 68, 97, 90],
    "Base":    [71, 52, 90, 64],
}
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11,
    "text.color": "#183247", "axes.labelcolor": "#183247",
    "xtick.color": "#435B6E", "ytick.color": "#435B6E",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.spines.bottom": False,
    "xtick.major.size": 0, "ytick.major.size": 0, "axes.axisbelow": True,
    "svg.fonttype": "none", "svg.hashsalt": "xplore", "pdf.fonttype": 42,
})
blue, orange, slate = "#115B9F", "#C55319", "#53687B"

fig, ax = plt.subplots(figsize=(8.2, 4.25), layout="constrained")
x = np.arange(len(metrics))
width = .235
for i, ((name, vals), color) in enumerate(zip(scores.items(), (blue, orange, "#8B9DAC"))):
    bars = ax.bar(x + (i - 1) * width, vals, width*.91, label=name, color=color)
    ax.bar_label(bars, fmt="%.4g", padding=3, fontsize=10)
ax.set(ylabel="Score (%)", ylim=(0, 114), yticks=[0, 25, 50, 75, 100])
ax.set_xticks(x, metrics)
ax.tick_params(axis="x", pad=8)
ax.grid(axis="y", lw=.8, color="#DFE7ED")
ax.axhline(0, color=slate, lw=1)
ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.01),
          ncols=3, columnspacing=2.0, frameon=False, handlelength=1.2)

for ext in ("png", "svg", "pdf"):
    fig.savefig(f"grouped-scores.{ext}", dpi=300)
plt.close(fig)
