"""
Figure 12 — Country Cluster Comparison: Thailand vs Peer Economies.

Stacked bar chart showing number of industries in each cluster (C0–C3)
for Thailand, Korea, Japan, Vietnam, China, Germany, USA, Malaysia, Indonesia.
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

from ..config import CLUSTER_COLORS, CLUSTER_LABELS


PEER_COUNTRIES = ["THA", "KOR", "JPN", "VNM", "CHN", "DEU", "USA", "MYS", "IDN"]


def make_figure(df_cluster: pd.DataFrame, out_path=None) -> plt.Figure:
    k = df_cluster["cluster"].nunique()

    peer_counts = {}
    for code in PEER_COUNTRIES:
        sub = df_cluster[df_cluster["country"] == code]
        if len(sub) == 0:
            continue
        peer_counts[code] = sub["cluster"].value_counts().reindex(range(k), fill_value=0)

    peer_df = pd.DataFrame(peer_counts).T
    present_peers = [c for c in PEER_COUNTRIES if c in peer_df.index]

    fig, ax = plt.subplots(figsize=(14, 9))
    fig.suptitle(
        "Figure 12: Cluster Composition — Thailand vs Peer Economies",
        fontsize=15, fontweight="bold",
    )

    x        = np.arange(len(present_peers))
    bottoms  = np.zeros(len(present_peers))
    stack_order = sorted(CLUSTER_COLORS.keys())   # C0 bottom → C3 top

    for c_id in stack_order:
        if c_id not in peer_df.columns:
            continue
        vals = peer_df.loc[present_peers, c_id].values.astype(float)
        ax.bar(x, vals, bottom=bottoms, width=0.6,
               color=CLUSTER_COLORS[c_id], edgecolor="white", linewidth=0.5,
               label=f"C{c_id}: {CLUSTER_LABELS[c_id]}")
        bottoms += vals

    # x labels, highlight THA
    xlabels = [
        f"{code}\n({len(df_cluster[df_cluster['country']==code])})"
        for code in present_peers
    ]
    ax.set_xticks(x)
    ax.set_xticklabels(xlabels, fontsize=13)
    if present_peers and present_peers[0] == "THA":
        ax.get_xticklabels()[0].set_fontweight("bold")
        ax.get_xticklabels()[0].set_color(CLUSTER_COLORS[3])

    ax.set_ylabel("Number of Industries (out of 50)", fontsize=13)
    ax.set_ylim(0, 55)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.09),
              ncol=4, fontsize=12, framealpha=0.95)

    ax.text(0.5, -0.16,
            "Note: Each economy has 50 industry sectors classified into 4 archetypes. "
            "Source: Authors' calculations from OECD ICIO (2025).",
            ha="center", fontsize=10, style="italic", color="gray",
            transform=ax.transAxes)

    fig.tight_layout()
    if out_path is not None:
        fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
        print(f"  Saved → {out_path.name}")
    return fig
