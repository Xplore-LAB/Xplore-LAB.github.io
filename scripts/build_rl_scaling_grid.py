"""Generate publication-grade 2x4 dual-Y-axis RL Scaling grid figure (PNG, SVG, PDF)."""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Latin Modern Roman", "DejaVu Serif", "Times New Roman"],
    "mathtext.fontset": "cm",
    "axes.linewidth": 0.9,
    "axes.edgecolor": "#222222",
    "figure.dpi": 300,
    "savefig.dpi": 300,
})

COLOR_SCORE = "#33496b"
COLOR_STEPS = "#c2574c"
COLOR_AXIS  = "#222222"
COLOR_GRID  = "#e6e6e6"
COLOR_YLEFT = "#5a6675"

PANELS = [
    ("Coding Experience",
     [0.12, 0.25, 0.37, 0.40, 0.50, 0.47, 0.49, 0.65, 0.60, 0.59, 0.54, 0.64, 0.62, 0.64, 0.72, 0.85, 0.60, 0.90, 0.81, 0.78, 0.89, 0.88],
     [0.15, 0.12, 0.10, 0.14, 0.13, 0.14, 0.27, 0.34, 0.48, 0.60, 0.70, 0.80, 0.88, 0.80, 0.77, 0.73, 0.68, 0.60, 0.55, 0.50, 0.52, 0.53]),
    ("General Tool Use",
     [0.05, 0.12, 0.15, 0.23, 0.31, 0.38, 0.40, 0.58, 0.60, 0.66, 0.73, 0.74, 0.81, 0.80, 0.89, 0.90, 0.92],
     [0.15, 0.18, 0.19, 0.22, 0.27, 0.34, 0.28, 0.24, 0.42, 0.39, 0.41, 0.56, 0.65, 0.79, 0.58, 0.82, 0.77]),
    ("Web Development",
     [0.16, 0.28, 0.31, 0.34, 0.28, 0.15, 0.31, 0.28, 0.60, 0.51, 0.66, 0.78, 0.82, 0.69, 0.64, 0.88],
     [0.57, 0.55, 0.26, 0.55, 0.61, 0.11, 0.60, 0.16, 0.38, 0.85, 0.86, 0.88, 0.81, 0.88, 0.90, 0.86]),
    ("Agentic Search",
     [0.18, 0.16, 0.38, 0.35, 0.76, 0.53, 0.61, 0.67, 0.73, 0.58, 0.51, 0.84],
     [0.31, 0.35, 0.36, 0.73, 0.52, 0.62, 0.55, 0.60, 0.67, 0.74, 0.83, 0.66]),
    ("Professional Workflows",
     [0.34, 0.48, 0.11, 0.18, 0.25, 0.28, 0.80, 0.76],
     [0.25, 0.20, 0.22, 0.28, 0.35, 0.48, 0.70, 0.87]),
    ("Office Deliverables",
     [0.18, 0.45, 0.51, 0.20, 0.26, 0.35, 0.50, 0.77, 0.84],
     [0.14, 0.09, 0.11, 0.22, 0.26, 0.36, 0.49, 0.62, 0.91]),
    ("Agentic Chart Understanding",
     [0.10, 0.24, 0.43, 0.26, 0.42, 0.42, 0.54, 0.72, 0.68, 0.79, 0.90, 0.87, 0.88, 0.83, 0.91],
     [0.22, 0.28, 0.32, 0.37, 0.48, 0.58, 0.66, 0.71, 0.74, 0.79, 0.82, 0.81, 0.80, 0.80, 0.81]),
    ("Agentic Visual Puzzles",
     [0.17, 0.34, 0.09, 0.35, 0.43, 0.48, 0.46, 0.58, 0.72, 0.82, 0.80, 0.89, 0.92, 0.86, 0.94],
     [0.09, 0.18, 0.17, 0.29, 0.46, 0.65, 0.76, 0.71, 0.78, 0.85, 0.81, 0.80, 0.81, 0.78, 0.80]),
]


def main() -> None:
    fig, axes = plt.subplots(2, 4, figsize=(13.2, 5.2))
    fig.patch.set_facecolor("white")

    for idx, (title, score, steps) in enumerate(PANELS):
        row, col = divmod(idx, 4)
        ax = axes[row, col]
        ax2 = ax.twinx()

        x = np.linspace(0.03, 0.97, len(score))
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1.02)
        ax2.set_ylim(0, 1.02)

        yticks = [0.2, 0.4, 0.6, 0.8]
        ax.set_yticks(yticks)
        ax2.set_yticks(yticks)
        ax.set_xticks([])
        ax.set_xticklabels([])
        ax.set_yticklabels([])
        ax2.set_yticklabels([])

        ax.yaxis.grid(True, color=COLOR_GRID, linewidth=0.65, zorder=0)
        ax.set_axisbelow(True)

        ax.tick_params(axis="y", direction="out", length=3, width=0.7, color="#666666")
        ax2.tick_params(axis="y", direction="out", length=3, width=0.7, color="#666666")

        for a in (ax, ax2):
            a.spines["top"].set_visible(False)
            a.spines["bottom"].set_color(COLOR_AXIS)
            a.spines["bottom"].set_linewidth(0.9)
            a.spines["left"].set_color(COLOR_AXIS)
            a.spines["left"].set_linewidth(0.9)
            a.spines["right"].set_color(COLOR_AXIS)
            a.spines["right"].set_linewidth(0.9)

        ax.plot(x, score, color=COLOR_SCORE, linewidth=1.45, linestyle="-", zorder=3)
        ax2.plot(x, steps, color=COLOR_STEPS, linewidth=1.3, linestyle=(0, (3.2, 2.0)), zorder=2)

        ax.plot(0, 1.02, marker="^", markersize=4.5, color=COLOR_AXIS,
                transform=ax.get_xaxis_transform(), clip_on=False, zorder=5)
        if col == 3:
            ax.plot(1, 1.02, marker="^", markersize=4.5, color=COLOR_AXIS,
                    transform=ax.get_xaxis_transform(), clip_on=False, zorder=5)

        ax.set_title(title, fontsize=11.5, color="#1a1a1a", pad=7)
        ax.set_xlabel("RL FLOPs", fontsize=10.5, color="#1a1a1a", labelpad=6)

        if col == 0:
            ax.set_ylabel("Score (%)", fontsize=10.5, color=COLOR_YLEFT, labelpad=6)
        if col == 3:
            ax2.set_ylabel("Avg. steps", fontsize=10.5, color=COLOR_STEPS, labelpad=10, rotation=90)

        if idx == 0:
            handles = [
                Line2D([0], [0], color=COLOR_SCORE, lw=1.5, ls="-", label="Score"),
                Line2D([0], [0], color=COLOR_STEPS, lw=1.35, ls=(0, (3.2, 2.0)), label="Avg. steps"),
            ]
            ax.legend(handles=handles, loc="upper left", frameon=False,
                      fontsize=9.5, handlelength=2.0, borderaxespad=0.4, labelspacing=0.35)

    plt.tight_layout(w_pad=1.5, h_pad=1.4)

    out_dir = Path(__file__).resolve().parent.parent / "img" / "figures"
    for ext in ("png", "svg", "pdf"):
        out = out_dir / f"rl-scaling-grid.{ext}"
        fig.savefig(out, bbox_inches="tight", facecolor="white", pad_inches=0.18)
        print("Saved:", out)


if __name__ == "__main__":
    main()
