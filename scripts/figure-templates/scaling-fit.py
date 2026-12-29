# Illustrative example. Replace the inputs before using it in a paper.
import numpy as np
import matplotlib.pyplot as plt

params = np.array([0.3, 1, 3, 10, 30, 90])
loss_a = np.array([3.60, 3.20, 2.90, 2.65, 2.45, 2.30])
loss_b = np.array([3.90, 3.60, 3.30, 3.05, 2.85, 2.70])

def fit_line(p, l):
    k, b = np.polyfit(np.log10(p), l, 1)
    xs = np.logspace(np.log10(p.min()), np.log10(p.max()), 50)
    return xs, k * np.log10(xs) + b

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

fig, ax = plt.subplots(figsize=(7.5, 4.2), layout="constrained")
for values, name, color, shape, line in [
    (loss_a, "Compute-optimal", blue, "o", "-"),
    (loss_b, "Under-trained", orange, "s", "--"),
]:
    ax.scatter(params, values, s=50, color=color, marker=shape,
               zorder=3, edgecolors="white", label=name)
    ax.plot(*fit_line(params, values), line, color=color, lw=1.65)
ax.set(xscale="log", xlabel="Parameters (B, log scale)",
       ylabel="Validation loss", ylim=(2, 4.15), xlim=(.1, 115))
ax.set_xticks([.1, 1, 10, 100], ["0.1", "1", "10", "100"])
ax.minorticks_off()
ax.tick_params(axis="x", pad=8)
ax.set_yticks([2, 2.5, 3, 3.5, 4])
ax.grid(axis="y", lw=.8, color="#DFE7ED")
ax.legend(loc="lower left", frameon=False)

for ext in ("png", "svg", "pdf"):
    fig.savefig(f"scaling-fit.{ext}", dpi=300)
plt.close(fig)
