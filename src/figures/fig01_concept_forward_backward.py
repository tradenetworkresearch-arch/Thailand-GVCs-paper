"""
Figure 1 — Forward vs Backward Centrality: Conceptual Diagram.

Reproduces the schematic in the paper (§3.2) showing how a supplier node S
with many downstream buyers has high forward centrality, while a buyer node B
with many upstream suppliers has high backward centrality.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch
from pathlib import Path


def make_figure(out_path: Path | None = None) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    fig.suptitle(
        "Figure 1: Concept of Forward and Backward Centrality",
        fontsize=16, fontweight="bold", y=1.01,
    )

    node_kw   = dict(boxstyle="circle,pad=0.5", fc="white", ec="black", lw=1.5)
    arrow_kw  = dict(arrowstyle="->", color="#555555", lw=1.5,
                     connectionstyle="arc3,rad=0.05")

    # ── (a) Forward Centrality ────────────────────────────────────────────────
    ax = axes[0]
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_title("(a) Forward Centrality (Supply-Side)", fontsize=13, fontweight="bold")

    positions = {"S": (2, 5), "B1": (7, 7.5), "B2": (7, 2.5)}
    for key, (x, y) in positions.items():
        color = "#B7950B" if key == "S" else "#2E86C1"
        ax.text(x, y, key, ha="center", va="center", fontsize=16, fontweight="bold",
                bbox=dict(boxstyle="circle,pad=0.5", fc=color, ec="black",
                          lw=2, alpha=0.85), color="white", zorder=5)

    for b in ["B1", "B2"]:
        ax.annotate("", xy=positions[b], xytext=positions["S"],
                    arrowprops=dict(arrowstyle="->", color="#555555", lw=1.8,
                                    connectionstyle="arc3,rad=0.05"))

    ax.text(1.0, 9.5, "Intermediate inputs\nflow downstream →",
            fontsize=9, color="#555", style="italic")
    ax.text(2, 0.5, "High forward centrality\n= important SUPPLIER",
            ha="center", fontsize=10, color="#B7950B", fontweight="bold")

    # ── (b) Backward Centrality ───────────────────────────────────────────────
    ax = axes[1]
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_title("(b) Backward Centrality (Demand-Side)", fontsize=13, fontweight="bold")

    positions2 = {"B": (8, 5), "S1": (3, 7.5), "S2": (3, 2.5)}
    for key, (x, y) in positions2.items():
        color = "#2E86C1" if key == "B" else "#117A65"
        ax.text(x, y, key, ha="center", va="center", fontsize=16, fontweight="bold",
                bbox=dict(boxstyle="circle,pad=0.5", fc=color, ec="black",
                          lw=2, alpha=0.85), color="white", zorder=5)

    for s in ["S1", "S2"]:
        ax.annotate("", xy=positions2["B"], xytext=positions2[s],
                    arrowprops=dict(arrowstyle="->", color="#555555", lw=1.8,
                                    connectionstyle="arc3,rad=-0.05"))

    ax.text(0.5, 9.5, "← Intermediate inputs\nflow from suppliers",
            fontsize=9, color="#555", style="italic")
    ax.text(8, 0.5, "High backward centrality\n= important BUYER",
            ha="center", fontsize=10, color="#2E86C1", fontweight="bold")

    ax.text(5, -0.8, "Source: Authors' illustration.",
            ha="center", fontsize=9, color="gray", style="italic",
            transform=ax.transAxes)

    fig.tight_layout()

    if out_path is not None:
        fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
        print(f"  Saved → {out_path.name}")

    return fig
