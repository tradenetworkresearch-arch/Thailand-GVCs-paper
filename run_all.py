#!/usr/bin/env python3
"""
run_all.py — Master pipeline for Thailand GVC Analysis.

Reproduces all 12 figures from the paper:
  "Thailand's Connectivity in Global Value Chains"

Usage:
    python run_all.py

Outputs are saved to results/figures/fig01.png … fig12.png
Intermediate panel data is saved to results/node_panel.csv
"""

import sys
from pathlib import Path

# ── ensure project root is on path ─────────────────────────────────────────
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.config import RESULTS_PATH, FIGURES_PATH
from src.data_loader import get_all_available_years
from src.centrality import (
    compute_all_years,
    build_all_ts,
    build_node_panel,
    build_node_features,
    aggregate_to_industry,
)
from src.clustering import run_clustering

from src.figures.fig01_concept_forward_backward import make_figure as fig01
from src.figures.fig02_concept_eigenvector import make_figure as fig02
from src.figures.fig03_04_network_maps import make_figure3, make_figure4
from src.figures.fig05_forward_centrality_ts import make_figure as fig05
from src.figures.fig06_backward_centrality_ts import make_figure as fig06
from src.figures.fig07_fwd_bwd_scatter import make_figure as fig07
from src.figures.fig08_global_industry_centrality import make_figure as fig08
from src.figures.fig09_thailand_butterfly import make_figure as fig09
from src.figures.fig10_thailand_fwd_heatmap import make_figure as fig10
from src.figures.fig11_thailand_bwd_heatmap import make_figure as fig11
from src.figures.fig12_cluster_comparison import make_figure as fig12

import matplotlib
matplotlib.use("Agg")   # non-interactive backend for script mode


def main():
    FIGURES_PATH.mkdir(parents=True, exist_ok=True)
    RESULTS_PATH.mkdir(parents=True, exist_ok=True)

    # ── 1. Discover years and compute centrality ────────────────────────────
    print("=" * 60)
    print("Step 1: Computing Bonacich-Katz centrality for all years …")
    available_years = get_all_available_years()
    print(f"  Found years: {available_years[0]}–{available_years[-1]} "
          f"({len(available_years)} years)")

    all_results = compute_all_years(available_years)

    # ── 2. Build time-series DataFrames ─────────────────────────────────────
    print("\nStep 2: Building time-series aggregates …")
    ts = build_all_ts(all_results)
    ts_fwd_total = ts["fwd_total"]
    ts_fwd_dom   = ts["fwd_domestic"]
    ts_fwd_for   = ts["fwd_foreign"]
    ts_bwd_total = ts["bwd_total"]
    ts_bwd_dom   = ts["bwd_domestic"]
    ts_bwd_for   = ts["bwd_foreign"]

    # ── 3. Build node panel and features ────────────────────────────────────
    print("\nStep 3: Building node panel …")
    panel_df = build_node_panel(all_results)
    panel_csv = RESULTS_PATH / "node_panel.csv"
    panel_df.to_csv(panel_csv, index=False)
    print(f"  Saved → {panel_csv.name}")

    df_nodes = build_node_features(panel_df)

    # ── 4. Clustering ────────────────────────────────────────────────────────
    print("\nStep 4: Running K-Means clustering …")
    df_cluster, _ = run_clustering(df_nodes)

    # ── 5. Industry aggregates for 2022 (Figure 8) ─────────────────────────
    print("\nStep 5: Computing 2022 industry aggregates …")
    last_year = available_years[-1]
    res_2022 = all_results[last_year]
    ind_fwd = aggregate_to_industry(
        res_2022["c_fwd_total"], res_2022["node_names"], res_2022["gross_output"]
    )
    ind_bwd = aggregate_to_industry(
        res_2022["c_bwd_total"], res_2022["node_names"], res_2022["gross_output"]
    )

    # ── 6. Generate figures ─────────────────────────────────────────────────
    print("\nStep 6: Generating figures …")

    fig01(out_path=FIGURES_PATH / "fig01.png")
    print("  [1/12] Concept: Forward vs Backward")

    fig02(out_path=FIGURES_PATH / "fig02.png")
    print("  [2/12] Concept: Eigenvector centrality")

    make_figure3(all_results, out_path=FIGURES_PATH / "fig03.png")
    print("  [3/12] GVC network map 1995")

    make_figure4(all_results, out_path=FIGURES_PATH / "fig04.png")
    print("  [4/12] GVC network map 2022")

    fig05(ts_fwd_total, out_path=FIGURES_PATH / "fig05.png")
    print("  [5/12] Forward centrality time series")

    fig06(ts_bwd_total, out_path=FIGURES_PATH / "fig06.png")
    print("  [6/12] Backward centrality time series")

    fig07(ts_fwd_total, ts_bwd_total, out_path=FIGURES_PATH / "fig07.png")
    print("  [7/12] Forward vs Backward scatter")

    fig08(ind_fwd, ind_bwd, out_path=FIGURES_PATH / "fig08.png")
    print("  [8/12] Global industry centrality")

    fig09(df_cluster, out_path=FIGURES_PATH / "fig09.png")
    print("  [9/12] Thailand butterfly chart")

    fig10(all_results, available_years, out_path=FIGURES_PATH / "fig10.png")
    print("  [10/12] Thailand forward centrality heatmap")

    fig11(all_results, available_years, out_path=FIGURES_PATH / "fig11.png")
    print("  [11/12] Thailand backward centrality heatmap")

    fig12(df_cluster, out_path=FIGURES_PATH / "fig12.png")
    print("  [12/12] Country cluster comparison")

    print("\n" + "=" * 60)
    print(f"Done! All figures saved to: {FIGURES_PATH}")


if __name__ == "__main__":
    main()
