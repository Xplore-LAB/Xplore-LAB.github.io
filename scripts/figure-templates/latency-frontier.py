# Illustrative example. Replace the inputs before using it in a paper.
import numpy as np
import matplotlib.pyplot as plt

# (latency_ms, accuracy)
models = [
    (40, 88.0), (60, 90.0), (90, 91.5), (150, 92.8), (260, 93.5),
    (120, 89.0), (180, 90.5), (230, 91.0), (100, 87.0), (300, 92.0),
]

def pareto_front(points):
    front, best = [], -np.inf
    for x, y in sorted(set(points), key=lambda p: (p[0], -p[1])):
        if y > best:
            front.append((x, y))
            best = y
    return front

front = pareto_front(models)
fx, fy = zip(*front)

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

fig, ax = plt.subplots(figsize=(8, 4.3), layout="constrained")
x = [*fx, 320]
y = [*fy, fy[-1]]
ax.fill_between(x, 86, y, step="post", color="#EAF3FA")
ax.step(x, y, where="post", lw=1.8, color=blue)
ax.scatter(fx, fy, s=76, color=blue, edgecolor="white", zorder=3,
           label="Pareto front")
dx, dy = zip(*(p for p in models if p not in front))
ax.scatter(dx, dy, marker="x", s=54, color=slate, lw=2, label="Dominated")
for a, b in front:
    ax.annotate(f"{b:.1f}%", (a, b), xytext=(-12 if a == fx[0] else 6, 8),
                textcoords="offset points", color=blue, weight="bold")
ax.set(xlim=(20, 320), ylim=(86, 94.7), xticks=[40, 60, 90, 150, 200, 260, 300],
       xlabel="Latency budget (ms)", ylabel="Accuracy (%)")
ax.grid(axis="y", color="#DFE7ED")
ax.legend(loc="lower right", ncol=2, frameon=False)

for ext in ("png", "svg", "pdf"):
    fig.savefig(f"latency-frontier.{ext}", dpi=300)
plt.close(fig)
