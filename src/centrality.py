"""
centrality.py — Bonacich-Katz eigenvector centrality with additive decomposition.

Implements Criscuolo & Timmis (2018) methodology:
  - Forward centrality  (supply-side)
  - Backward centrality (demand-side)
  - Additive decomposition: c_total = c_domestic + c_foreign
  - Production-weighted aggregation to country/industry level
"""

import numpy as np
import pandas as pd
from scipy import linalg

from .config import LAMBDA as DEFAULT_LAMBDA
from .data_loader import get_region_indices, load_icio_data


# ── Normalisation matrices ────────────────────────────────────────────────────

def make_forward_weight_matrix(Z: np.ndarray) -> np.ndarray:
    """Column-normalised: W_ij^F = z_ij / sum_k z_kj  (eq. 1 in paper)."""
    W = np.zeros_like(Z, dtype=np.float64)
    col_sums = Z.sum(axis=0)
    mask = col_sums > 0
    W[:, mask] = Z[:, mask] / col_sums[mask]
    return W


def make_backward_weight_matrix(Z: np.ndarray) -> np.ndarray:
    """Row-normalised: W_ij^B = z_ij / sum_k z_ik  (eq. 2 in paper)."""
    W = np.zeros_like(Z, dtype=np.float64)
    row_sums = Z.sum(axis=1)
    mask = row_sums > 0
    W[mask, :] = Z[mask, :] / row_sums[mask, np.newaxis]
    return W


# ── Core centrality ───────────────────────────────────────────────────────────

def decompose_centrality(
    Z: np.ndarray,
    node_names: list[str],
    direction: str = "forward",
    lambd: float = DEFAULT_LAMBDA,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Compute Bonacich-Katz centrality with domestic/foreign decomposition.

    Parameters
    ----------
    Z          : intermediate flow matrix (n × n)
    node_names : list of "ISO_INDUSTRY" strings
    direction  : "forward" or "backward"
    lambd      : discount factor (paper uses 0.5)

    Returns
    -------
    c_total, c_foreign, c_domestic  — all normalised so mean = 1.0
    """
    n   = Z.shape[0]
    eta = (1 - lambd) * n

    unique_regions = sorted({nm.split("_")[0] for nm in node_names})

    # Build W (always used as W^T inside the Leontief inverse)
    if direction == "forward":
        W = make_forward_weight_matrix(Z)
    else:
        W = make_backward_weight_matrix(Z).T   # transposed for backward

    # M = (I - λ W^T)^{-1}   [eq. 3]
    I_n = np.eye(n)
    M   = linalg.solve(I_n - lambd * W, I_n)

    # Domestic mask (block-diagonal by country)
    dom_mask = np.zeros((n, n), dtype=bool)
    for region in unique_regions:
        idx = get_region_indices(node_names, region)
        dom_mask[np.ix_(idx, idx)] = True

    M_dom = M * dom_mask
    M_fgn = M * (~dom_mask)

    ones = np.ones(n)
    c_total_raw = eta * M     @ ones
    c_dom_raw   = eta * M_dom @ ones
    c_fgn_raw   = eta * M_fgn @ ones

    # Normalise so sum(c_total) = n  ⟹  mean = 1
    norm = n / c_total_raw.sum()
    return c_total_raw * norm, c_fgn_raw * norm, c_dom_raw * norm


# ── Aggregation (OECD §38: production-weighted average) ──────────────────────

def aggregate_to_region(
    c: np.ndarray,
    node_names: list[str],
    gross_output: np.ndarray,
) -> pd.Series:
    codes = [n.split("_")[0] for n in node_names]
    df    = pd.DataFrame({"r": codes, "c": c, "go": gross_output})
    df["go_r"] = df.groupby("r")["go"].transform("sum")
    eps = np.finfo(float).eps
    df["w"]  = df["go"] / df["go_r"].replace(0, eps)
    df["wc"] = df["c"] * df["w"]
    return df.groupby("r")["wc"].sum().sort_values(ascending=False)


def aggregate_to_industry(
    c: np.ndarray,
    node_names: list[str],
    gross_output: np.ndarray,
) -> pd.Series:
    codes = ["_".join(n.split("_")[1:]) for n in node_names]
    df    = pd.DataFrame({"ind": codes, "c": c, "go": gross_output})
    df["go_ind"] = df.groupby("ind")["go"].transform("sum")
    eps = np.finfo(float).eps
    df["w"]  = df["go"] / df["go_ind"].replace(0, eps)
    df["wc"] = df["c"] * df["w"]
    return df.groupby("ind")["wc"].sum().sort_values(ascending=False)


# ── Multi-year pipeline ───────────────────────────────────────────────────────

def compute_year(year: int, lambd: float = DEFAULT_LAMBDA) -> dict:
    """Compute all centrality measures for one year."""
    Z, node_names, regions, industries, gross_output = load_icio_data(
        year, verbose=False
    )

    c_ft, c_ff, c_fd = decompose_centrality(Z, node_names, "forward",  lambd)
    c_bt, c_bf, c_bd = decompose_centrality(Z, node_names, "backward", lambd)

    return {
        "node_names":      node_names,
        "regions":         regions,
        "industries":      industries,
        "gross_output":    gross_output,
        # node-level
        "c_fwd_total":     c_ft, "c_fwd_foreign": c_ff, "c_fwd_domestic": c_fd,
        "c_bwd_total":     c_bt, "c_bwd_foreign": c_bf, "c_bwd_domestic": c_bd,
        "c_total_oecd":    0.5 * (c_ft + c_bt),
        "c_total_foreign": 0.5 * (c_ff + c_bf),
        "c_total_domestic":0.5 * (c_fd + c_bd),
        # region-level (prod-weighted)
        "region_fwd_total":    aggregate_to_region(c_ft, node_names, gross_output),
        "region_fwd_foreign":  aggregate_to_region(c_ff, node_names, gross_output),
        "region_fwd_domestic": aggregate_to_region(c_fd, node_names, gross_output),
        "region_bwd_total":    aggregate_to_region(c_bt, node_names, gross_output),
        "region_bwd_foreign":  aggregate_to_region(c_bf, node_names, gross_output),
        "region_bwd_domestic": aggregate_to_region(c_bd, node_names, gross_output),
        "region_total_oecd":   aggregate_to_region(0.5*(c_ft+c_bt), node_names, gross_output),
        "region_total_foreign":aggregate_to_region(0.5*(c_ff+c_bf), node_names, gross_output),
        "region_total_domestic":aggregate_to_region(0.5*(c_fd+c_bd),node_names,gross_output),
    }


def compute_all_years(years: list[int], lambd: float = DEFAULT_LAMBDA) -> dict:
    """Run centrality computation for every year and return results dict."""
    results = {}
    print(f"  {'Year':<6} {'Sum err':>10} {'Decomp err':>12}")
    print(f"  {'-'*6} {'-'*10} {'-'*12}")
    for year in years:
        try:
            r = compute_year(year, lambd)
            n   = len(r["node_names"])
            s_err = abs(r["c_fwd_total"].sum() - n)
            d_err = max(
                np.abs(r["c_fwd_total"] - r["c_fwd_foreign"] - r["c_fwd_domestic"]).max(),
                np.abs(r["c_bwd_total"] - r["c_bwd_foreign"] - r["c_bwd_domestic"]).max(),
            )
            ok = "✓" if s_err < 1e-5 and d_err < 1e-9 else "✗"
            print(f"  {year:<6} {ok}  {s_err:>9.2e}  {d_err:>12.2e}")
            results[year] = r
        except Exception as exc:   # noqa: BLE001
            print(f"  {year:<6} ERROR: {exc}")
    return results


# ── Time-series DataFrames ────────────────────────────────────────────────────

def build_region_ts(all_results: dict, metric: str) -> pd.DataFrame:
    years       = sorted(all_results)
    all_regions = sorted({r for y in years for r in all_results[y]["regions"]})
    df = pd.DataFrame(index=all_regions, columns=years, dtype=float)
    for y in years:
        for region, val in all_results[y][metric].items():
            df.loc[region, y] = val
    return df


def build_all_ts(all_results: dict) -> dict[str, pd.DataFrame]:
    keys = [
        "region_fwd_total", "region_fwd_foreign", "region_fwd_domestic",
        "region_bwd_total", "region_bwd_foreign", "region_bwd_domestic",
        "region_total_oecd", "region_total_foreign", "region_total_domestic",
    ]
    return {k.replace("region_", ""): build_region_ts(all_results, k) for k in keys}


# ── Panel data export ─────────────────────────────────────────────────────────

def build_node_panel(all_results: dict) -> pd.DataFrame:
    from .config import REGION_NAMES, INDUSTRY_NAMES
    rows = []
    for year in sorted(all_results):
        r = all_results[year]
        for i, node in enumerate(r["node_names"]):
            parts = node.split("_")
            country  = parts[0]
            sector   = "_".join(parts[1:])
            rows.append({
                "year":         year,
                "country":      country,
                "sector":       sector,
                "node":         node,
                "fwd_total":    r["c_fwd_total"][i],
                "fwd_foreign":  r["c_fwd_foreign"][i],
                "fwd_domestic": r["c_fwd_domestic"][i],
                "bwd_total":    r["c_bwd_total"][i],
                "bwd_foreign":  r["c_bwd_foreign"][i],
                "bwd_domestic": r["c_bwd_domestic"][i],
                "total_oecd":   r["c_total_oecd"][i],
                "gross_output": r["gross_output"][i],
            })
    df = pd.DataFrame(rows)
    df["country_name"] = df["country"].map(REGION_NAMES)
    df["sector_name"]  = df["sector"].map(INDUSTRY_NAMES)
    return df


def build_node_features(panel_df: pd.DataFrame) -> pd.DataFrame:
    """Engineer 11 time-series features per node for K-Means clustering."""
    from scipy.stats import linregress
    from .config import REGION_NAMES, INDUSTRY_NAMES, COUNTRY_MEGA_REGION

    panel_df = panel_df.copy()
    panel_df["fwd_foreign_ratio"] = panel_df["fwd_foreign"] / (panel_df["fwd_total"] + 1e-10)
    panel_df["bwd_foreign_ratio"] = panel_df["bwd_foreign"] / (panel_df["bwd_total"] + 1e-10)

    records = []
    for node_id, grp in panel_df.sort_values(["node", "year"]).groupby("node"):
        country  = grp["country"].iloc[0]
        sector   = grp["sector"].iloc[0]
        last     = grp[grp["year"] == grp["year"].max()].iloc[0]
        first    = grp[grp["year"] == grp["year"].min()].iloc[0]
        n_yrs    = grp["year"].max() - grp["year"].min()

        def cagr(v0, v1):
            if v0 <= 0 or v1 <= 0 or n_yrs == 0:
                return 0.0
            return ((v1 / v0) ** (1.0 / n_yrs) - 1.0) * 100

        def slope(series):
            vals = series.dropna().values
            if len(vals) < 3:
                return 0.0
            return linregress(np.arange(len(vals)), vals).slope

        def vol(series):
            pct = series.pct_change().dropna() * 100
            return pct.std() if len(pct) >= 2 else 0.0

        records.append({
            "node":                   node_id,
            "country":                country,
            "industry":               sector,
            # 11 features
            "fwd_total_2022":         last["fwd_total"],
            "bwd_total_2022":         last["bwd_total"],
            "fwd_foreign_ratio_2022": last["fwd_foreign_ratio"],
            "bwd_foreign_ratio_2022": last["bwd_foreign_ratio"],
            "fwd_cagr":               cagr(first["fwd_total"], last["fwd_total"]),
            "bwd_cagr":               cagr(first["bwd_total"], last["bwd_total"]),
            "fwd_trend_slope":        slope(grp["fwd_total"]),
            "bwd_trend_slope":        slope(grp["bwd_total"]),
            "fwd_volatility":         vol(grp["fwd_total"]),
            "bwd_volatility":         vol(grp["bwd_total"]),
            "fwd_bwd_ratio_2022":     last["fwd_total"] / (last["bwd_total"] + 1e-10),
            # metadata
            "country_name":           REGION_NAMES.get(country, country),
            "industry_name":          INDUSTRY_NAMES.get(sector, sector),
            "mega_region":            COUNTRY_MEGA_REGION.get(country, "Other"),
        })

    return pd.DataFrame(records)
