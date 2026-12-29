# Illustrative example. Replace the inputs before using it in a paper.
import numpy as np
import matplotlib.pyplot as plt

epochs = np.arange(0, 51)
okc = 34.4 - (34.4 - 15.6) * (1 - np.exp(-epochs / 8))
qa = 34.4 - 6.4 * (1 - np.exp(-epochs / 20))
base = np.full_like(epochs, 34.4, dtype=float)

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

fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
ax.fill_between(epochs, okc-1.2, okc+1.2, color=blue, alpha=.13, lw=0)
for name, values, color, line in [
    ("Base", base, slate, ":"),
    ("QA-SFT", qa, orange, "--"),
    ("OKC-SFT", okc, blue, "-"),
]:
    ax.plot(epochs, values, color=color, ls=line, lw=2.2)
    ax.plot(epochs[-1], values[-1], "o", color=color, ms=6)
    ax.annotate(f"{name}   {values[-1]:.1f}%", (epochs[-1], values[-1]),
                xytext=(9, 0), textcoords="offset points",
                va="center", color=color, weight="bold")
ax.set(xlim=(0, 72), ylim=(10, 37), xlabel="Training epoch",
       ylabel="Hallucination rate (%)", xticks=range(0, 51, 10))
ax.grid(axis="y", color="#DFE7ED")

for ext in ("png", "svg", "pdf"):
    fig.savefig(f"training-curves.{ext}", dpi=300)
plt.close(fig)
