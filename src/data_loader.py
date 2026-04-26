"""
data_loader.py — ICIO data loading and validation.

Loads OECD Inter-Country Input-Output (ICIO) CSV files and returns the
intermediate-flow matrix Z, node names, and gross-output vector.
"""

import numpy as np
import pandas as pd
from pathlib import Path
from typing import Optional

from .config import DATA_FOLDERS, EXPECTED_ECONOMIES, EXPECTED_INDUSTRIES


# ── Helpers ───────────────────────────────────────────────────────────────────

def _is_valid_node(name: str) -> bool:
    """Exclude non-industry rows (OUT, TAX, VAL, etc.)."""
    parts = name.split("_")
    if len(parts) < 2:
        return False
    region = parts[0]
    if len(region) != 3:
        return False
    return region not in ("OUT", "TAX", "VAL")


def get_data_file_path(year: int) -> Path:
    for folder in DATA_FOLDERS.values():
        fp = folder / f"{year}_SML.csv"
        if fp.exists():
            return fp
    raise FileNotFoundError(f"No ICIO data file found for year {year}")


def get_all_available_years() -> list[int]:
    years = []
    for folder in DATA_FOLDERS.values():
        if folder.exists():
            for f in sorted(folder.glob("*_SML.csv")):
                try:
                    years.append(int(f.stem.replace("_SML", "")))
                except ValueError:
                    pass
    return sorted(years)


# ── Main loader ───────────────────────────────────────────────────────────────

def load_icio_data(
    year: int,
    verbose: bool = True,
) -> tuple[np.ndarray, list[str], list[str], list[str], np.ndarray]:
    """Load a single ICIO year file.

    Returns
    -------
    Z            : (n, n) float64 — intermediate flow matrix
    node_names   : list of "ISO_INDUSTRY" strings, length n
    regions      : sorted list of ISO-3 country codes
    industries   : sorted list of ISIC industry codes
    gross_output : (n,) float64 — gross output by node
    """
    fp = get_data_file_path(year)
    if verbose:
        print(f"  Loading {fp.name} ...", end=" ")

    df = pd.read_csv(fp, index_col=0)

    valid = [n for n in df.index if _is_valid_node(n) and n in df.columns]
    Z = df.loc[valid, valid].values.astype(np.float64)

    if "OUT" in df.columns:
        gross_output = df.loc[valid, "OUT"].values.astype(np.float64)
    else:
        gross_output = Z.sum(axis=1)

    regions    = sorted({n.split("_")[0] for n in valid})
    industries = sorted({"_".join(n.split("_")[1:]) for n in valid})

    if verbose:
        print(f"{len(valid):,} nodes  ({len(regions)} regions × {len(industries)} ind.)")

    return Z, valid, regions, industries, gross_output


def get_region_indices(node_names: list[str], region: str) -> list[int]:
    return [i for i, n in enumerate(node_names) if n.startswith(region + "_")]


def validate_dimensions(regions, industries):
    assert len(regions)    == EXPECTED_ECONOMIES,   (
        f"Expected {EXPECTED_ECONOMIES} economies, got {len(regions)}")
    assert len(industries) == EXPECTED_INDUSTRIES,  (
        f"Expected {EXPECTED_INDUSTRIES} industries, got {len(industries)}")
