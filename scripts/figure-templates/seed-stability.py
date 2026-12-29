# Illustrative example. Replace the inputs before using it in a paper.
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
data = {
    "Base": rng.normal(88.0, 2.5, 30),
    "+Aug": rng.normal(86.5, 3.0, 30),
    "+OKC": rng.normal(90.5, 1.8, 30),
    "Full": rng.normal(92.5, 1.2, 30),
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

fig, ax = plt.subplots(figsize=(7.2, 4.4), layout="constrained")
colors = ["#61798D", orange, blue, "#087F72"]
# Display each observation once. The box shows quartiles, whiskers use 1.5 IQR.
for x, ((name, vals), color) in enumerate(zip(data.items(), colors), start=1):
    jitter = rng.uniform(-.115, .115, size=len(vals))
    ax.scatter(x+.25+jitter, vals, s=19, color=color, alpha=.68,
               edgecolor="white", linewidth=.45)
    ax.boxplot([vals], positions=[x-.09], widths=.34,
               showfliers=False, whis=1.5, patch_artist=True,
               boxprops=dict(facecolor=color+"22", color=color, lw=1.4),
               medianprops=dict(color=color, lw=2.2),
               whiskerprops=dict(color=color), capprops=dict(color=color))
ax.set_xticks(range(1, len(data)+1), list(data))
ax.set(xlim=(.42, 4.59), ylabel="Accuracy (%)", xlabel="Method")
ax.margins(y=.1)
ax.grid(axis="y", color="#DFE7ED", lw=.8)

for ext in ("png", "svg", "pdf"):
    fig.savefig(f"seed-stability.{ext}", dpi=300)
plt.close(fig)
