"""
Figure 7 — Backward vs Forward Centrality Scatter (country-level, 1995 & 2022).

Log-log scatter with country labels; diagonal = symmetry line.
Highlights structural shift from tri-polar to China-dominated world.
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from ..config import COLORS, get_country_color, REGION_NAMES


LABEL_SET = {
    "THA", "CHN", "USA", "DEU", "JPN", "KOR", "VNM", "IND",
    "MYS", "IDN", "SGP", "GBR", "FRA", "BRA", "RUS", "SAU",
}


def make_figure(
    ts_fwd_total: pd.DataFrame,
    ts_bwd_total: pd.DataFrame,
    out_path=None,
) -> plt.Figure:
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle(
        "Figure 7: Forward vs Backward Centrality — Country Level (1995 & 2022)",
        fontsize=15, fontweight="bold",
    )

    for ax, year in zip(axes, [1995, 2022]):
        if year not in ts_fwd_total.columns:
            ax.set_visible(False)
            continue

        fwd_v = ts_fwd_total[year].dropna()
        bwd_v = ts_bwd_total[year].dropna()
        countries = fwd_v.index.intersection(bwd_v.index)

        # Background points
        for r in countries:
            if r in ("ROW",) or r in LABEL_SET:
                continue
            ax.scatter(fwd_v[r], bwd_v[r], c=COLORS["light"], s=20,
                       zorder=2, alpha=0.5)

        # Labelled points
        for r in LABEL_SET:
            if r not in fwd_v.index or r == "ROW":
                continue
            cc = get_country_color(r)
            s = 180 if r == "THA" else (130 if r in ("CHN", "USA") else 70)
            ec = "black" if r in ("THA", "CHN", "USA") else "#555"
            ax.scatter(fwd_v[r], bwd_v[r], c=cc, s=s, zorder=5,
                       edgecolors=ec, linewidths=0.9)
            fw = "bold" if r in ("THA", "CHN", "USA") else "normal"
            ax.annotate(r, (fwd_v[r], bwd_v[r]), fontsize=9.5,
                        fontweight=fw, color=cc,
                        xytext=(5, 4), textcoords="offset points")

        # Diagonal symmetry line
        lo = min(fwd_v[fwd_v > 0].min(), bwd_v[bwd_v > 0].min()) * 0.8
        hi = max(fwd_v.max(), bwd_v.max()) * 1.3
        ax.plot([lo, hi], [lo, hi], "k--", alpha=0.25, lw=0.9)

        ax.set_xscale("log"); ax.set_yscale("log")
        ax.set_xlabel("Forward Centrality Score", fontsize=12)
        ax.set_ylabel("Backward Centrality Score", fontsize=12)
        ax.set_title(f"({'a' if year == 1995 else 'b'}) {year}",
                     fontweight="bold", fontsize=14)

    fig.tight_layout()
    if out_path is not None:
        fig.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
        print(f"  Saved → {out_path.name}")
    return fig
