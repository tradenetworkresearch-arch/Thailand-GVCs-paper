"""
Figure 11 — Heatmap: Thailand Backward Centrality by Industry × Year (1995–2022).

Mirror of Figure 10 but for backward (demand-side) centrality.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from matplotlib.colors import PowerNorm

from ..config import INDUSTRY_NAMES


def make_figure(
    all_results: dict,
    available_years: list[int],
    out_path=None,
) -> plt.Figure:
    tha_data: dict[str, dict[int, float]] = {}

    display_years = [y for y in available_years if y % 3 == 0 or y == available_years[-1]]
    if available_years[0] not in display_years:
        display_years = [available_years[0]] + display_years

    for year in display_years:
        r = all_results[year]
        for i, node in enumerate(r["node_names"]):
            if node.startswith("THA_"):
                ind = "_".join(node.split("_")[1:])
                tha_data.setdefault(ind, {})[year] = r["c_bwd_total"][i]

    hm = pd.DataFrame(tha_data).T[display_years]
    hm = hm.sort_values(hm.columns[-1], ascending=False)

    fig, ax = plt.subplots(figsize=(12, 15))
    fig.suptitle(
        "Figure 11: Thailand Backward Centrality by Industry (1995–2022)",
        fontsize=15, fontweight="bold",
    )

    sns.heatmap(
        hm,
        annot=hm.round(3),
        fmt="g",
        cmap="YlOrRd",
        linewidths=0.4,
        ax=ax,
        norm=PowerNorm(gamma=0.5, vmin=0, vmax=hm.max().max()),
        cbar_kws={"label": "Backward Total Centrality", "shrink": 0.55},
        annot_kws={"size": 8},
    )

    ylabels = [
        f"{ind}: {INDUSTRY_NAMES.get(ind, ind)[:32]}"
        for ind in hm.index
    ]
    ax.set_yticklabels(ylabels, rotation=0, fontsize=9)
    ax.set_xticklabels(hm.columns, rotation=45, ha="right", fontsize=10)
    ax.set_xlabel("Year", fontsize=12)
    ax.set_ylabel("Industry", fontsize=12)

    ax.text(0.5, -0.04,
            "Source: Authors' calculations from OECD ICIO (2025). "
            "Colour intensity ∝ backward centrality (power-normalised).",
            ha="center", fontsize=9, color="gray", style="italic",
            transform=ax.transAxes)

    fig.tight_layout()
    if out_path is not None:
        fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
        print(f"  Saved → {out_path.name}")
    return fig
