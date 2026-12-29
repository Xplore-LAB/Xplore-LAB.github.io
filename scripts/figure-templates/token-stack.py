# Illustrative example. Replace the inputs before using it in a paper.
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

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

# One repeated causal block, omitting normalization and residual paths.
layers = [
    ("Input tokens", "B × L"),
    ("Token + position embedding", "B × L × d"),
    ("Masked multi-head attention", "B × L × d"),
    ("Feed-forward network", "B × L × d"),
    ("LM head + softmax", "B × L × |V|"),
]
fig, ax = plt.subplots(figsize=(6.15, 5.4))
fig.subplots_adjust(left=.02, right=.98, bottom=.03, top=.98)
ax.set(xlim=(0, 10), ylim=(0, 10.1))
ax.axis("off")
ys = [.7, 2.47, 4.4, 6.17, 8.08]
ax.add_patch(Rectangle((2.35, 3.54), 6.4, 3.51, fill=False,
                       edgecolor=slate, linestyle=(0, (4, 3)), lw=1))
ax.text(9.29, 5.27, "× N", va="center", ha="center", fontsize=13)
for i, ((label, shape), y) in enumerate(zip(layers, ys)):
    repeat = i in (2, 3)
    ax.add_patch(FancyBboxPatch(
        (2.61, y - .55), 5.88, 1.10, boxstyle="round,pad=0,rounding_size=.14",
        facecolor="#EAF4FC" if repeat else "#F4F7FA",
        edgecolor=blue if repeat else "#A7B7C3", lw=1.2))
    ax.text(5.55, y, label, ha="center", va="center", fontsize=11.4)
    ax.text(2.09, y, shape, ha="right", va="center", size=9.8, color=slate)
    end = ys[i+1] - .56 if i < len(ys) - 1 else 9.33
    ax.annotate("", (5.55, end), (5.55, y+.55),
                arrowprops=dict(arrowstyle="-|>", color=slate, lw=1.25,
                                mutation_scale=12, shrinkA=1, shrinkB=1))
ax.text(5.55, 9.67, "Next-token probabilities", ha="center", va="center",
        weight="bold", color=blue, fontsize=12)

for ext in ("png", "svg", "pdf"):
    fig.savefig(f"token-stack.{ext}", dpi=300)
plt.close(fig)
