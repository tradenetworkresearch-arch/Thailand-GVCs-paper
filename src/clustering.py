"""
clustering.py — K-Means clustering pipeline for GVC industry classification.

Uses 11 engineered features from the centrality panel to cluster all
4,050 country-industry nodes into 4 archetypes (K=4, optimal by Silhouette).
"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import (
    silhouette_score, calinski_harabasz_score, davies_bouldin_score,
)

from .config import CLUSTER_COLORS, CLUSTER_LABELS

CLUSTERING_FEATURES = [
    "fwd_total_2022",
    "bwd_total_2022",
    "fwd_foreign_ratio_2022",
    "bwd_foreign_ratio_2022",
    "fwd_cagr",
    "bwd_cagr",
    "fwd_trend_slope",
    "bwd_trend_slope",
    "fwd_volatility",
    "bwd_volatility",
    "fwd_bwd_ratio_2022",
]

RANDOM_STATE = 42
K_OPTIMAL    = 4   # validated by Silhouette score (see paper §3.6)


# ── Preprocessing ─────────────────────────────────────────────────────────────

def preprocess(df_nodes: pd.DataFrame) -> tuple[np.ndarray, pd.DataFrame]:
    """Exclude ROW, scale features. Returns (X_scaled, df_cluster)."""
    df = df_nodes[df_nodes["country"] != "ROW"].copy().reset_index(drop=True)
    scaler   = StandardScaler()
    X_scaled = scaler.fit_transform(df[CLUSTERING_FEATURES])
    return X_scaled, df


# ── K-Means fit ───────────────────────────────────────────────────────────────

def fit_kmeans(
    X_scaled: np.ndarray,
    k: int = K_OPTIMAL,
    n_init: int = 50,
) -> tuple[np.ndarray, KMeans]:
    km = KMeans(n_clusters=k, n_init=n_init, max_iter=500, random_state=RANDOM_STATE)
    labels = km.fit_predict(X_scaled)
    return labels, km


# ── Cluster label assignment ──────────────────────────────────────────────────

def assign_cluster_labels(
    df_cluster: pd.DataFrame,
    cluster_col: str = "cluster",
) -> dict[int, str]:
    """Auto-label clusters based on centroid profile.

    Rules (paper §4.3):
      C1  → highest overall centrality level   → GVC Hubs
      C2  → highest growth (CAGR)              → Rising / Fast-Growing
      C3  → negative/lowest growth             → Peripheral / Declining
      C0  → remainder (low level, low growth)  → Peripheral / Domestic
    """
    cents = df_cluster.groupby(cluster_col)[CLUSTERING_FEATURES].mean()

    level_score  = cents[["fwd_total_2022",  "bwd_total_2022"]].mean(axis=1)
    growth_score = cents[["fwd_cagr",         "bwd_cagr"]].mean(axis=1)

    assigned = {}
    remaining = set(cents.index)

    # Highest level → Hub
    hub = level_score.idxmax()
    assigned[hub] = "High-Centrality GVC Hubs"
    remaining.discard(hub)

    # Highest growth → Rising
    growing = growth_score.loc[list(remaining)].idxmax()
    assigned[growing] = "Rising / Fast-Growing Nodes"
    remaining.discard(growing)

    # Lowest growth → Declining
    declining = growth_score.loc[list(remaining)].idxmin()
    assigned[declining] = "Peripheral / Declining"
    remaining.discard(declining)

    # Last → Domestic/Peripheral
    for c in remaining:
        assigned[c] = "Peripheral / Domestic-Oriented"

    return assigned


# ── Main pipeline ─────────────────────────────────────────────────────────────

def run_clustering(df_nodes: pd.DataFrame) -> pd.DataFrame:
    """Full pipeline: preprocess → K-Means → label → return df_cluster."""
    X_scaled, df_cluster = preprocess(df_nodes)
    labels, km = fit_kmeans(X_scaled)
    df_cluster["cluster"] = labels

    # Quality metrics
    sil = silhouette_score(X_scaled, labels)
    ch  = calinski_harabasz_score(X_scaled, labels)
    db  = davies_bouldin_score(X_scaled, labels)
    print(f"  K-Means (K=4) quality:  Silhouette={sil:.4f}  CH={ch:.1f}  DB={db:.4f}")

    # Cluster sizes
    for c in range(K_OPTIMAL):
        n_c = (labels == c).sum()
        print(f"    C{c}: {n_c:5,} nodes ({n_c/len(labels)*100:.1f}%)")

    cluster_labels = assign_cluster_labels(df_cluster)
    df_cluster["cluster_label"] = df_cluster["cluster"].map(cluster_labels)
    df_cluster["cluster_color"] = df_cluster["cluster"].map(CLUSTER_COLORS)

    return df_cluster, cluster_labels
