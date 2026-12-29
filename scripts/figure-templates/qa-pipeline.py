# Illustrative example. Replace the inputs before using it in a paper.
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

stages = [
    ("Raw QA Pairs", "858 pairs", False),
    ("Rule Filtering", "schema rules", True),
    ("Ontology Align", "KG mapping", True),
    ("SFT Dataset", "611 pairs", False),
]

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

fig, ax = plt.subplots(figsize=(9.0, 2.65))
fig.subplots_adjust(left=.01, right=.99, bottom=.02, top=.98)
ax.set(xlim=(0, 16), ylim=(0, 4.4))
ax.axis("off")

for i, (title, note, active) in enumerate(stages):
    x = 0.16 + 4.1 * i
    accent = blue if active else slate
    ax.text(x + 1.68, 3.73, f"Stage {i+1}", ha="center", color=accent, size=10)
    ax.add_patch(FancyBboxPatch(
        (x, 1.32), 3.36, 1.97, boxstyle="round,pad=0,rounding_size=0.13",
        facecolor="#EAF4FC" if active else "#F5F8FA",
        edgecolor=accent, linewidth=1.25 if active else .85))
    ax.text(x + 1.68, 2.59, title, ha="center", weight="bold", size=11.6)
    ax.text(x + 1.68, 1.92, note, ha="center", size=10.5, color=slate)
    if i < 3:
        ax.annotate("", (x + 4.1, 2.3), (x + 3.36, 2.3),
                    arrowprops=dict(arrowstyle="-|>", color=slate, lw=1.3,
                                    mutation_scale=13, shrinkA=1, shrinkB=1))
ax.plot([4.26, 4.26, 11.72, 11.72], [1.13, .92, .92, 1.13], color=blue, lw=1)
ax.text(7.99, .35, "Ontology-guided construction", ha="center", color=blue)

for ext in ("png", "svg", "pdf"):
    fig.savefig(f"qa-pipeline.{ext}", dpi=300)
plt.close(fig)
