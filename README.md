# Thailand GVCs

Reproducible Python code for the paper:

> **"Thailand's Connectivity in Global Value Chains"**
> Using Bonacich-Katz Eigenvector Centrality (1995–2022)

---

## Overview

This repository reproduces all 12 figures in the paper from raw OECD ICIO data.
The pipeline computes Bonacich-Katz centrality for 81 economies × 50 industries
over 28 years, decomposes it into domestic and foreign components, and applies
K-Means clustering to identify GVC participation archetypes.

---

## Data

Data source: **OECD Inter-Country Input-Output (ICIO) Tables 2025 edition**  
URL: <https://www.oecd.org/en/data/datasets/icio.html>

Place the OECD ICIO CSV files under `data/` following this structure:

```
data/
  1995-2000_SML/
    1995_SML.csv  …  2000_SML.csv
  2001-2005_SML/
    2001_SML.csv  …  2005_SML.csv
  2006-2010_SML/
    2006_SML.csv  …  2010_SML.csv
  2011-2015_SML/
    2011_SML.csv  …  2015_SML.csv
  2016-2022_SML/
    2016_SML.csv  …  2022_SML.csv
```

Each CSV is an ICIO transaction matrix with 4,050 rows × 4,050 columns  
(81 economies × 50 industries), followed by final-demand and value-added rows.

---

## Setup

```bash
# Clone / download this repository
git clone https://github.com/YOUR_USERNAME/Thailand-GVCs.git
cd Thailand-GVCs

# Create a virtual environment
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate

# Install dependencies
pip install -e .
```

---

## Run

```bash
python run_all.py
```

This will:
1. Compute Bonacich-Katz centrality for every year (1995–2022)
2. Save an intermediate node panel to `results/node_panel.csv`
3. Run K-Means clustering (K=4)
4. Generate all 12 figures to `results/figures/fig01.png` … `fig12.png`

---

## Output Figures

| File | Paper Figure | Description |
|---|---|---|
| `fig01.png` | Fig 1 | Concept: Forward vs Backward linkages |
| `fig02.png` | Fig 2 | Concept: Eigenvector centrality (hub effect) |
| `fig03.png` | Fig 3 | GVC network map, 1995 |
| `fig04.png` | Fig 4 | GVC network map, 2022 |
| `fig05.png` | Fig 5 | Forward centrality time series (selected economies) |
| `fig06.png` | Fig 6 | Backward centrality time series (selected economies) |
| `fig07.png` | Fig 7 | Forward vs Backward scatter plot (1995 & 2022) |
| `fig08.png` | Fig 8 | Top-10 global industries by centrality (2022) |
| `fig09.png` | Fig 9 | Thailand: industry-level forward-backward butterfly |
| `fig10.png` | Fig 10 | Thailand forward centrality heatmap by industry & year |
| `fig11.png` | Fig 11 | Thailand backward centrality heatmap by industry & year |
| `fig12.png` | Fig 12 | Cluster composition — Thailand vs peer economies |

---

## Methodology

### Bonacich-Katz Centrality

$$c = \eta (I - \lambda W^\top)^{-1} \mathbf{1}$$

where $\lambda = 0.5$, $\eta = (1-\lambda) \times n = 2025$, and $W$ is
either the forward (column-normalised) or backward (row-normalised) trade-share matrix.

### Additive Decomposition (Criscuolo & Timmis 2018)

$$c_{\text{total}} = c_{\text{domestic}} + c_{\text{foreign}}$$

Domestic paths use only within-country flows; foreign paths use cross-border flows.

### K-Means Clustering

- **K = 4** (optimal by Silhouette score)  
- **11 features**: centrality levels, foreign ratios, CAGR, trend slopes, volatility, and forward-backward ratio (all measured using 2022 endpoint and 1995–2022 trajectory)
- **Cluster archetypes**:  
  - C0 — Peripheral / Domestic (≈65%)  
  - C1 — High-Centrality GVC Hubs (≈2%)  
  - C2 — Rising / Fast-Growing (≈17%)  
  - C3 — Peripheral / Declining (≈17%)

---

## Project Structure

```
Thailand-GVCs/
├── data/                     # OECD ICIO CSV files (symlink or copy)
├── results/
│   ├── figures/              # Generated figure PNGs
│   └── node_panel.csv        # Intermediate panel data
├── src/
│   ├── config.py             # Constants, colour palettes, reference tables
│   ├── data_loader.py        # ICIO CSV loader
│   ├── centrality.py         # Bonacich-Katz computation + decomposition
│   ├── clustering.py         # K-Means pipeline
│   └── figures/
│       ├── fig01_concept_forward_backward.py
│       ├── fig02_concept_eigenvector.py
│       ├── fig03_04_network_maps.py
│       ├── fig05_forward_centrality_ts.py
│       ├── fig06_backward_centrality_ts.py
│       ├── fig07_fwd_bwd_scatter.py
│       ├── fig08_global_industry_centrality.py
│       ├── fig09_thailand_butterfly.py
│       ├── fig10_thailand_fwd_heatmap.py
│       ├── fig11_thailand_bwd_heatmap.py
│       └── fig12_cluster_comparison.py
└── run_all.py                # Master pipeline entry point
```

---

## Citation

If you use this code, please cite the paper and the data source:

- **Paper**: [Authors]. *Thailand's Connectivity in Global Value Chains*. [Year].
- **Data**: OECD (2025). *Inter-Country Input-Output (ICIO) Tables*. OECD Publishing.
- **Method**: Criscuolo, C. & Timmis, J. (2018). *GVCs and Centrality: Mapping Key Hubs, Spokes and the Periphery*. OECD Productivity Working Papers, No. 12.

---

## License

MIT License — free to use, modify, and distribute with attribution.
