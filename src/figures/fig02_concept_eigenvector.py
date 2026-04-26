"""
Figure 2 — Eigenvector (Bonacich-Katz) Centrality: Conceptual Diagram.

Shows that node A has the highest eigenvector centrality because it is
connected—directly and indirectly—to many important nodes, capturing
both direct and cascade effects throughout the GVC network.
"""

import matplotlib.pyplot as plt


def make_figure(out_path=None) -> plt.Figure:
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.set_xlim(0, 10); ax.set_ylim(0, 10)
    ax.axis("off")
    fig.suptitle(
        "Figure 2: Eigenvector Centrality — Hub Node Captures Cascade Connections",
        fontsize=15, fontweight="bold",
    )

    # Positions
    pos = {
        "A":  (5.0, 5.0),
        "B":  (2.5, 7.5),
        "C":  (7.5, 7.5),
        "D":  (2.5, 2.5),
        "E":  (7.5, 2.5),
        "b1": (1.0, 8.8),
        "b2": (1.0, 6.5),
        "c1": (9.0, 8.8),
        "c2": (9.0, 6.5),
    }

    node_colors = {
        "A": "#C0392B",
        "B": "#2471A3", "C": "#2471A3",
        "D": "#117A65", "E": "#117A65",
        "b1": "#AED6F1", "b2": "#AED6F1",
        "c1": "#AED6F1", "c2": "#AED6F1",
    }
    node_sizes  = {"A": 0.7, "B": 0.45, "C": 0.45, "D": 0.45, "E": 0.45,
                   "b1": 0.28, "b2": 0.28, "c1": 0.28, "c2": 0.28}
    node_labels = {"A": "A", "B": "B", "C": "C", "D": "D", "E": "E",
                   "b1": "b₁", "b2": "b₂", "c1": "c₁", "c2": "c₂"}

    # Edges
    edges = [
        ("A", "B"), ("A", "C"), ("A", "D"), ("A", "E"),
        ("B", "b1"), ("B", "b2"), ("C", "c1"), ("C", "c2"),
    ]
    for (u, v) in edges:
        x0, y0 = pos[u]; x1, y1 = pos[v]
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle="-", color="#888888", lw=1.5,
                                    connectionstyle="arc3,rad=0.0"))

    # Draw nodes
    for node, (x, y) in pos.items():
        r = node_sizes[node]
        circle = plt.Circle((x, y), r, color=node_colors[node],
                             ec="black", lw=1.5, zorder=4)
        ax.add_patch(circle)
        ax.text(x, y, node_labels[node], ha="center", va="center",
                fontsize=14 if node == "A" else 10,
                fontweight="bold" if node == "A" else "normal",
                color="white" if node in ("A","B","C","D","E") else "#2C3E50",
                zorder=5)

    # Annotations
    ax.text(pos["B"][0] - 0.8, pos["B"][1] + 0.8, "Indirect\nconnections\n(Tier 2)",
            fontsize=8, color="#555", style="italic", ha="center")
    ax.text(pos["C"][0] + 0.8, pos["C"][1] + 0.8, "Indirect\nconnections\n(Tier 2)",
            fontsize=8, color="#555", style="italic", ha="center")
    ax.text(5.0, 0.3, "Highest eigenvector\ncentrality (Hub)",
            fontsize=10, color="#C0392B", fontweight="bold", ha="center")

    ax.text(0.5, -0.05, "Source: Authors' illustration.",
            ha="center", fontsize=9, color="gray", style="italic",
            transform=ax.transAxes)

    fig.tight_layout()
    if out_path is not None:
        fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
        print(f"  Saved → {out_path.name}")
    return fig
