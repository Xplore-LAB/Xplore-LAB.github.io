# Illustrative example. Replace the inputs before using it in a paper.
import numpy as np
import matplotlib.pyplot as plt

lrs = [1e-4, 3e-4, 1e-3, 3e-3, 1e-2]
accs = {
    "depth 12": [85.1, 86.8, 87.9, 86.2, 83.5],
    "depth 18": [85.8, 87.9, 89.1, 87.4, 84.0],
    "depth 24": [85.9, 88.4, 89.8, 87.0, 83.2],
    "depth 30": [85.2, 87.6, 88.9, 85.8, 81.4],
}

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11.5,
    "text.color": "#182D42", "axes.labelcolor": "#182D42",
    "xtick.color": "#455D70", "ytick.color": "#455D70",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.spines.bottom": False,
    "xtick.major.size": 0, "ytick.major.size": 0,
    "axes.axisbelow": True, "pdf.fonttype": 42, "svg.fonttype": "none", "svg.hashsalt": "xplore",
})
blue, orange, slate = "#115B9F", "#C55319", "#53687B"

fig, axes = plt.subplots(2, 2, figsize=(8, 5), sharex=True, sharey=True,
                         layout="constrained")
fig.get_layout_engine().set(wspace=.12, hspace=.08)
for ax, (name, acc) in zip(axes.flat, accs.items()):
    best = int(np.argmax(acc))
    ax.set(xscale="log", ylim=(80, 91), yticks=[80, 83, 86, 89])
    ax.set_xticks(lrs, ["0.0001", "0.0003", "0.001", "0.003", "0.01"])
    ax.minorticks_off()
    ax.tick_params(axis="x", labelsize=9.3)
    ax.margins(x=.09)
    ax.set_title(name.capitalize(), loc="left", weight="bold", fontsize=13)
    ax.set_title(f"{acc[best]:.1f}%", loc="right", color=orange, fontsize=13)
    ax.grid(axis="y", color="#DFE7ED")
    ax.plot(lrs, acc, "o-", color=blue, lw=2, ms=5)
    ax.plot(lrs[best], acc[best], "o", ms=9, mfc="white", mec=orange, mew=2)
fig.supxlabel("Learning rate (log scale)", fontsize=12)
fig.supylabel("Accuracy (%)", fontsize=12)

for ext in ("png", "svg", "pdf"):
    fig.savefig(f"learning-rate.{ext}", dpi=300)
plt.close(fig)
