"""
Figure 5 — Evolution of Forward Centrality (country-level, 1995–2022).

Two panels:
  (a) Major economies + Thailand
  (b) ASEAN economies
"""

import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

from ..config import REGION_NAMES, get_country_style


def make_figure(ts_fwd_total: pd.DataFrame, out_path=None) -> plt.Figure:
    """
    Parameters
    ----------
    ts_fwd_total : DataFrame indexed by ISO-3 country, columns = years
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle(
        "Figure 5: Evolution of Forward Centrality (1995–2022)",
        fontsize=16, fontweight="bold",
    )

    major = ["CHN", "USA", "DEU", "JPN", "GBR", "FRA", "ITA", "KOR", "THA"]
    asean = ["THA", "VNM", "MYS", "IDN", "SGP", "PHL"]

    for ax, countries, title in [
        (axes[0], major, "(a) Major Economies + Thailand"),
        (axes[1], asean, "(b) ASEAN Economies"),
    ]:
        for code in countries:
            if code not in ts_fwd_total.index:
                continue
            c, lw, ls, mk = get_country_style(code)
            label = code if ax is axes[0] else f"{code} ({REGION_NAMES.get(code, code)[:12]})"
            ts_fwd_total.loc[code].plot(
                ax=ax, label=label, linewidth=lw * 1.3,
                linestyle=ls, color=c,
                marker=mk, markersize=5, markevery=4,
            )

        ax.set_title(title, fontweight="bold", fontsize=14)
        ax.set_ylabel("Forward Centrality (country-level)", fontsize=12)
        ax.set_xlabel("")
        ax.tick_params(axis="x", rotation=45, labelsize=11)
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.18),
                  ncol=3, fontsize=10, framealpha=0.95)

    fig.tight_layout()
    if out_path is not None:
        fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
        print(f"  Saved → {out_path.name}")
    return fig
