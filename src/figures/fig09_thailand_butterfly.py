"""
Figure 9 — Thailand Industry Butterfly Chart (Backward ← | → Forward).

Horizontal diverging bar chart: backward centrality extends LEFT,
forward centrality extends RIGHT. Industries sorted by total centrality.
Bars coloured by cluster membership (C0–C3).
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pandas as pd

from ..config import CLUSTER_COLORS, CLUSTER_LABELS, INDUSTRY_NAMES


def make_figure(df_cluster: pd.DataFrame, out_path=None) -> plt.Figure:
    """
    Parameters
    ----------
    df_cluster : node-level DataFrame with cluster, fwd_total_2022, bwd_total_2022
                 filtered to all countries (Thailand rows will be selected inside)
    """
    tha = df_cluster[df_cluster["country"] == "THA"].copy()
    tha["total_centrality"] = tha["fwd_total_2022"] + tha["bwd_total_2022"]
    tha = tha.sort_values("total_centrality", ascending=False).reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(16, 12))
    fig.suptitle(
        "Figure 9: Thailand — Backward and Forward Centrality by Industry (2022)",
        fontsize=15, fontweight="bold", y=1.01,
    )

    y_labels  = []
    y_colors  = []
    y_pos_list = []
    y_pos = 0

    for _, row in tha.iterrows():
        c     = int(row["cluster"])
        color = CLUSTER_COLORS.get(c, "#95A5A6")
        fwd   = row["fwd_total_2022"]
        bwd   = row["bwd_total_2022"]

        ax.barh(y_pos, -bwd, height=0.7, color=color, alpha=0.55,
                edgecolor="white", linewidth=0.3)
        ax.barh(y_pos,  fwd, height=0.7, color=color, alpha=0.90,
                edgecolor="white", linewidth=0.3)

        ind_code = row["industry"]
        ind_name = INDUSTRY_NAMES.get(ind_code, ind_code)[:24]
        y_labels.append(f"{ind_code}: {ind_name}")
        y_colors.append(color)
        y_pos_list.append(y_pos)
        y_pos += 1

    ax.set_yticks(y_pos_list)
    ax.set_yticklabels(y_labels, fontsize=9)
    for tick, clr in zip(ax.get_yticklabels(), y_colors):
        tick.set_color(clr)
    ax.invert_yaxis()
    ax.axvline(0, color="black", linewidth=0.9)

    # x-axis: show absolute values
    xticks = ax.get_xticks()
    ax.set_xticklabels([f"{abs(x):.1f}" for x in xticks])
    ax.set_xlabel("Centrality Score", fontsize=13)

    # Direction labels
    ax.text(-0.01, -0.03, "← Backward (Customer)", transform=ax.transAxes,
            fontsize=12, fontweight="bold", ha="right", color="#555")
    ax.text(1.01, -0.03, "Forward (Supplier) →", transform=ax.transAxes,
            fontsize=12, fontweight="bold", ha="left", color="#555")

    # Legend
    legend_handles = [
        mpatches.Patch(color=CLUSTER_COLORS[c],
                       label=f"C{c}: {CLUSTER_LABELS[c]}")
        for c in sorted(CLUSTER_COLORS)
    ]
    ax.legend(handles=legend_handles, loc="lower right",
              fontsize=10, framealpha=0.95, ncol=2)

    fig.tight_layout()
    if out_path is not None:
        fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
        print(f"  Saved → {out_path.name}")
    return fig
