# Illustrative example. Replace the inputs before using it in a paper.
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

cm = np.array([
    [0.92, 0.04, 0.02, 0.01, 0.01],
    [0.06, 0.85, 0.05, 0.03, 0.01],
    [0.03, 0.07, 0.88, 0.02, 0.00],
    [0.01, 0.03, 0.04, 0.90, 0.02],
    [0.01, 0.01, 0.02, 0.05, 0.91],
])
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

assert np.allclose(cm.sum(axis=1), 1)
cmap = LinearSegmentedColormap.from_list("paper", ["#F2F7FB", blue])
fig, ax = plt.subplots(figsize=(5.3, 4.3), layout="constrained")
im = ax.pcolormesh(np.arange(6)-.5, np.arange(6)-.5, cm,
                   cmap=cmap, vmin=0, vmax=1, edgecolor="white", lw=1)
ax.invert_yaxis()
ax.set_aspect("equal")
for i, j in np.ndindex(cm.shape):
    ax.text(j, i, f"{cm[i, j]:.2f}", ha="center", va="center",
            weight="bold" if i == j else "normal",
            color="white" if cm[i, j] > .65 else "#24455D")
ax.set_xticks(range(5), list("ABCDE"))
ax.set_yticks(range(5), list("ABCDE"))
ax.set(xlabel="Predicted class", ylabel="True class")
bar = fig.colorbar(im, ax=ax, shrink=.88, pad=.06, label="Row fraction")
bar.outline.set_visible(False)
bar.solids.set_rasterized(False)

for ext in ("png", "svg", "pdf"):
    fig.savefig(f"confusion-matrix.{ext}", dpi=300)
plt.close(fig)
