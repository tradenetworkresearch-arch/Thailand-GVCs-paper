"""
Figure 8 — Top Global Industries by Forward and Backward Centrality (2022).

Horizontal bar charts (top 25 industries each direction),
coloured by broad sector type: Primary / Manufacturing / Utilities-Construction / Services.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pandas as pd

from ..config import INDUSTRY_NAMES, INDUSTRY_SECTOR, SECTOR_COLORS


def make_figure(
    ind_fwd: pd.Series,
    ind_bwd: pd.Series,
    out_path=None,
) -> plt.Figure:
    """
    Parameters
    ----------
    ind_fwd : industry-level forward centrality (production-weighted avg, 2022)
    ind_bwd : industry-level backward centrality
    """
    fig, axes = plt.subplots(1, 2, figsize=(13, 9))
    fig.suptitle(
        "Figure 8: Global Industry Centrality — Forward and Backward (2022)",
        fontsize=15, fontweight="bold",
    )

    for ax, data_series, dir_label in [
        (axes[0], ind_fwd, "Forward"),
        (axes[1], ind_bwd, "Backward"),
    ]:
        top = data_series.sort_values(ascending=True).tail(25)
        y_pos = np.arange(len(top))

        bar_colors = [
            SECTOR_COLORS.get(INDUSTRY_SECTOR.get(ind, "Services"), "#28A745")
            for ind in top.index
        ]

        ax.barh(y_pos, top.values, color=bar_colors,
                edgecolor="white", linewidth=0.3, height=0.7)

        labels = [
            f'{ind}: {INDUSTRY_NAMES.get(ind, ind).split(",")[0][:28]}'
            for ind in top.index
        ]
        ax.set_yticks(y_pos)
        ax.set_yticklabels(labels, fontsize=9.5)
        ax.set_xlabel(f"{dir_label} Centrality (production-weighted avg.)", fontsize=12)
        ax.set_title(f"(a) {dir_label}" if dir_label == "Forward" else f"(b) {dir_label}",
                     fontweight="bold", fontsize=13)

        # Add value labels
        for i, (v, ind) in enumerate(zip(top.values, top.index)):
            ax.text(v + 0.01, i, f"{v:.3f}", va="center", fontsize=8,
                    color="#2C3E50")

    # Legend
    legend_handles = [
        mpatches.Patch(color=SECTOR_COLORS[s], label=s)
        for s in ["Primary", "Manufacturing", "Utilities", "Services"]
    ]
    fig.legend(handles=legend_handles, loc="lower center",
               ncol=4, fontsize=11, framealpha=0.9, bbox_to_anchor=(0.5, -0.02))

    fig.tight_layout()
    if out_path is not None:
        fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
        print(f"  Saved → {out_path.name}")
    return fig
