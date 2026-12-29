# Illustrative example. Replace the inputs before using it in a paper.
import numpy as np
import matplotlib.pyplot as plt

dims = ["Capability", "Preference", "Context", "Cost Eff.", "Speed"]
model_a = [0.90, 0.60, 0.85, 0.50, 0.70]
model_b = [0.70, 0.85, 0.60, 0.80, 0.55]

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

fig, ax = plt.subplots(figsize=(6.9, 4.65))
ax.set_aspect("equal")
ax.axis("off")
fig.subplots_adjust(left=0, right=1, top=1, bottom=0)
ax.set(xlim=(-1.67, 1.67), ylim=(-1.41, 1.41))
angles = np.pi/2 - np.arange(len(dims)) * 2*np.pi/len(dims)
unit = np.array([np.cos(angles), np.sin(angles)])
for r in [.25, .5, .75, 1]:
    ax.plot(*np.c_[unit, unit[:, 0]]*r, color="#D5DFE6", lw=.85)
for name, (x, y) in zip(dims, unit.T):
    ax.plot([0, x], [0, y], color="#D5DFE6", lw=.85)
    align = "center" if abs(x) < .1 else ("left" if x > 0 else "right")
    ax.text(1.13*x, 1.13*y, name, ha=align, va="center")
for vals, color, label, mark in [(model_a, blue, "Model A", "o-"),
                                  (model_b, orange, "Model B", "s--")]:
    xy = unit * vals
    ax.plot(*np.c_[xy, xy[:, 0]], mark, color=color, lw=1.7,
            label=label, markersize=5, markeredgecolor="white")
    ax.fill(*xy, color=color, alpha=.09)
ax.legend(frameon=False, loc="lower center", ncols=2, bbox_to_anchor=(.5, -.005))
ax.text(0, 1.30, "Common scale  0 – 1", ha="center", color=slate, size=9)

for ext in ("png", "svg", "pdf"):
    fig.savefig(f"model-radar.{ext}", dpi=300)
plt.close(fig)
