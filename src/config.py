"""
config.py — Shared constants, colour palettes, industry/country reference tables.

Mirrors the methodology in:
  Criscuolo, C., & Timmis, J. (2018). GVCs and centrality: mapping key hubs,
  spokes and the periphery. OECD Productivity Working Papers, No. 12.
"""

from pathlib import Path
import matplotlib.pyplot as plt

# ── Paths ─────────────────────────────────────────────────────────────────────
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH    = PROJECT_ROOT / "data" / "Data"
RESULTS_PATH = PROJECT_ROOT / "results"
FIGURES_PATH = RESULTS_PATH / "figures"

RESULTS_PATH.mkdir(parents=True, exist_ok=True)
FIGURES_PATH.mkdir(parents=True, exist_ok=True)

DATA_FOLDERS = {
    "1995-2000": DATA_PATH / "1995-2000_SML",
    "2001-2005": DATA_PATH / "2001-2005_SML",
    "2006-2010": DATA_PATH / "2006-2010_SML",
    "2011-2015": DATA_PATH / "2011-2015_SML",
    "2016-2022": DATA_PATH / "2016-2022_SML",
}

# ── Methodology parameters ───────────────────────────────────────────────────
LAMBDA             = 0.5
EXPECTED_ECONOMIES = 81
EXPECTED_INDUSTRIES = 50
EXPECTED_NODES     = EXPECTED_ECONOMIES * EXPECTED_INDUSTRIES   # 4,050

YEAR_START = 1995
YEAR_END   = 2022

# ── Colour system ─────────────────────────────────────────────────────────────
COLORS = {
    "total":    "#2C3E50",
    "foreign":  "#922B21",
    "domestic": "#2471A3",
    "forward":  "#2471A3",
    "backward": "#117A65",
    "positive": "#1E8449",
    "negative": "#C0392B",
    "primary":  "#2C3E50",
    "light":    "#D5D8DC",
    "neutral":  "#95A5A6",
}

COUNTRY_COLORS = {
    "THA": "#B7950B", "CHN": "#C0392B", "USA": "#1A5276",
    "DEU": "#117A65", "JPN": "#6C3483", "GBR": "#2E86C1",
    "FRA": "#CA6F1E", "ITA": "#839192", "KOR": "#148F77",
    "VNM": "#27AE60", "MYS": "#5DADE2", "IDN": "#873600",
    "SGP": "#8E44AD", "PHL": "#17A589", "IND": "#D35400",
    "BGD": "#AF601A", "TWN": "#2C3E50", "ROW": "#AAB7B8",
}

MEGA_COLORS = {
    "Factory_Asia":     "#2471A3",
    "Factory_Europe":   "#C0392B",
    "Factory_Americas": "#1E8449",
    "Other":            "#95A5A6",
}

# Cluster colours (K=4: C0 peripheral, C1 hub, C2 rising, C3 declining)
CLUSTER_COLORS = {
    0: "#95A5A6",   # C0: Peripheral / Domestic
    1: "#C0392B",   # C1: High-Centrality GVC Hubs
    2: "#27AE60",   # C2: Rising / Fast-Growing
    3: "#E67E22",   # C3: Peripheral / Declining
}

CLUSTER_LABELS = {
    0: "Peripheral / Domestic-Oriented",
    1: "High-Centrality GVC Hubs",
    2: "Rising / Fast-Growing Nodes",
    3: "Peripheral / Declining",
}

# ── Country reference ─────────────────────────────────────────────────────────
REGION_NAMES = {
    "AGO": "Angola",                "ARE": "United Arab Emirates",
    "ARG": "Argentina",             "AUS": "Australia",
    "AUT": "Austria",               "BEL": "Belgium",
    "BGD": "Bangladesh",            "BGR": "Bulgaria",
    "BLR": "Belarus",               "BRA": "Brazil",
    "BRN": "Brunei Darussalam",     "CAN": "Canada",
    "CHE": "Switzerland",           "CHL": "Chile",
    "CHN": "China",                 "CIV": "Côte d'Ivoire",
    "CMR": "Cameroon",              "COD": "Dem. Rep. of Congo",
    "COL": "Colombia",              "CRI": "Costa Rica",
    "CYP": "Cyprus",                "CZE": "Czechia",
    "DEU": "Germany",               "DNK": "Denmark",
    "EGY": "Egypt",                 "ESP": "Spain",
    "EST": "Estonia",               "FIN": "Finland",
    "FRA": "France",                "GBR": "United Kingdom",
    "GRC": "Greece",                "HKG": "Hong Kong (China)",
    "HRV": "Croatia",               "HUN": "Hungary",
    "IDN": "Indonesia",             "IND": "India",
    "IRL": "Ireland",               "ISL": "Iceland",
    "ISR": "Israel",                "ITA": "Italy",
    "JOR": "Jordan",                "JPN": "Japan",
    "KAZ": "Kazakhstan",            "KHM": "Cambodia",
    "KOR": "Korea",                 "LAO": "Lao PDR",
    "LTU": "Lithuania",             "LUX": "Luxembourg",
    "LVA": "Latvia",                "MAR": "Morocco",
    "MEX": "Mexico",                "MLT": "Malta",
    "MMR": "Myanmar",               "MYS": "Malaysia",
    "NGA": "Nigeria",               "NLD": "Netherlands",
    "NOR": "Norway",                "NZL": "New Zealand",
    "PAK": "Pakistan",              "PER": "Peru",
    "PHL": "Philippines",           "POL": "Poland",
    "PRT": "Portugal",              "ROU": "Romania",
    "ROW": "Rest of the World",     "RUS": "Russian Federation",
    "SAU": "Saudi Arabia",          "SEN": "Senegal",
    "SGP": "Singapore",             "STP": "São Tomé and Príncipe",
    "SVK": "Slovakia",              "SVN": "Slovenia",
    "SWE": "Sweden",                "THA": "Thailand",
    "TUN": "Tunisia",               "TUR": "Türkiye",
    "TWN": "Chinese Taipei",        "UKR": "Ukraine",
    "USA": "United States",         "VNM": "Viet Nam",
    "ZAF": "South Africa",
}

COUNTRY_MEGA_REGION = {
    **{c: "Factory_Asia"     for c in ["CHN","JPN","KOR","TWN","HKG","SGP","THA","VNM",
                                        "MYS","IDN","PHL","IND","BGD","KHM","MMR","LAO",
                                        "BRN","PAK","AUS","NZL"]},
    **{c: "Factory_Europe"   for c in ["DEU","GBR","FRA","ITA","ESP","NLD","BEL","AUT",
                                        "CHE","SWE","NOR","DNK","FIN","IRL","POL","CZE",
                                        "HUN","SVK","ROU","BGR","GRC","HRV","SVN","EST",
                                        "LVA","LTU","LUX","MLT","CYP","ISL","PRT","TUR",
                                        "UKR","BLR","RUS","KAZ"]},
    **{c: "Factory_Americas" for c in ["USA","CAN","MEX","BRA","ARG","CHL","COL","PER",
                                        "CRI"]},
    **{c: "Other"            for c in ["SAU","ARE","ZAF","EGY","NGA","CMR","COD","AGO",
                                        "SEN","MAR","TUN","JOR","ISR","STP","ROW"]},
}

# ── Geographic coordinates (approximate, 80 economies) ───────────────────────
GEO_COORDS = {
    "USA": (-95, 38),  "CAN": (-100, 55), "MEX": (-102, 23), "BRA": (-50, -12),
    "ARG": (-64, -34), "CHL": (-71, -33), "COL": (-74, 4),   "PER": (-76, -10),
    "CRI": (-84, 10),
    "GBR": (-2, 54),   "FRA": (2, 47),    "DEU": (10, 51),   "ITA": (12, 42),
    "ESP": (-4, 40),   "PRT": (-8, 39),   "NLD": (5, 52),    "BEL": (4, 51),
    "AUT": (14, 47),   "CHE": (8, 47),    "SWE": (15, 62),   "NOR": (10, 60),
    "DNK": (10, 56),   "FIN": (26, 64),   "IRL": (-8, 53),   "POL": (20, 52),
    "CZE": (15, 50),   "HUN": (19, 47),   "SVK": (19, 49),   "ROU": (25, 46),
    "BGR": (25, 43),   "GRC": (22, 39),   "HRV": (16, 46),   "SVN": (15, 46),
    "EST": (25, 59),   "LVA": (24, 57),   "LTU": (24, 55),   "LUX": (6, 50),
    "MLT": (14, 36),   "CYP": (33, 35),   "ISL": (-19, 65),  "TUR": (35, 39),
    "CHN": (105, 35),  "JPN": (138, 36),  "KOR": (128, 36),  "TWN": (121, 24),
    "HKG": (114, 22),  "SGP": (104, 1),   "THA": (101, 14),  "VNM": (106, 16),
    "MYS": (102, 4),   "IDN": (117, -3),  "PHL": (122, 13),  "KHM": (105, 13),
    "MMR": (97, 18),   "LAO": (103, 17),  "BRN": (115, 4),   "IND": (79, 22),
    "BGD": (90, 24),   "PAK": (70, 30),   "AUS": (134, -25), "NZL": (172, -42),
    "RUS": (60, 60),   "KAZ": (67, 48),   "UKR": (32, 49),   "BLR": (28, 53),
    "SAU": (45, 25),   "ARE": (54, 24),   "ISR": (35, 31),   "JOR": (37, 31),
    "EGY": (30, 27),   "ZAF": (25, -30),  "NGA": (8, 10),    "CMR": (12, 4),
    "COD": (24, -1),   "AGO": (18, -12),  "SEN": (-14, 15),  "MAR": (-6, 32),
    "TUN": (9, 34),    "COL": (-74, 4),   "STP": (7, 1),
}

# ── Industry classification ───────────────────────────────────────────────────
INDUSTRY_NAMES = {
    "A01": "Agriculture & hunting",
    "A02": "Forestry & logging",
    "A03": "Fishing & aquaculture",
    "B05": "Mining of coal & lignite",
    "B06": "Extraction of crude petroleum",
    "B07": "Mining of metal ores",
    "B08": "Other mining & quarrying",
    "B09": "Mining support service activities",
    "C10T12": "Food, beverages & tobacco",
    "C13T15": "Textiles, apparel & leather",
    "C16": "Wood & cork products",
    "C17_18": "Paper products & printing",
    "C19": "Coke & refined petroleum",
    "C20": "Chemicals & chemical products",
    "C21": "Pharmaceuticals",
    "C22": "Rubber & plastic products",
    "C23": "Other non-metallic mineral products",
    "C24A": "Basic iron & steel",
    "C24B": "Non-ferrous metals",
    "C25": "Fabricated metal products",
    "C26": "Computer, electronic & optical",
    "C27": "Electrical equipment",
    "C28": "Machinery & equipment n.e.c.",
    "C29": "Motor vehicles & trailers",
    "C301": "Building of ships & boats",
    "C302T309": "Other transport equipment",
    "C31T33": "Furniture & other manufacturing",
    "D": "Electricity, gas & air conditioning",
    "E": "Water supply & waste management",
    "F": "Construction",
    "G": "Wholesale & retail trade",
    "H49": "Land transport & pipelines",
    "H50": "Water transport",
    "H51": "Air transport",
    "H52": "Warehousing & transport support",
    "H53": "Postal & courier activities",
    "I": "Accommodation & food services",
    "J58T60": "Publishing & broadcasting",
    "J61": "Telecommunications",
    "J62_63": "IT & information services",
    "K": "Financial & insurance activities",
    "L": "Real estate activities",
    "M": "Professional, scientific & technical",
    "N": "Administrative & support services",
    "O": "Public administration & defence",
    "P": "Education",
    "Q": "Human health & social work",
    "R": "Arts, entertainment & recreation",
    "S": "Other service activities",
    "T": "Households as employers",
}

INDUSTRY_SECTOR = {
    "A01": "Primary", "A02": "Primary", "A03": "Primary",
    "B05": "Primary", "B06": "Primary", "B07": "Primary",
    "B08": "Primary", "B09": "Primary",
    "C10T12": "Manufacturing", "C13T15": "Manufacturing", "C16": "Manufacturing",
    "C17_18": "Manufacturing", "C19": "Manufacturing", "C20": "Manufacturing",
    "C21": "Manufacturing", "C22": "Manufacturing", "C23": "Manufacturing",
    "C24A": "Manufacturing", "C24B": "Manufacturing", "C25": "Manufacturing",
    "C26": "Manufacturing", "C27": "Manufacturing", "C28": "Manufacturing",
    "C29": "Manufacturing", "C301": "Manufacturing", "C302T309": "Manufacturing",
    "C31T33": "Manufacturing",
    "D": "Utilities", "E": "Utilities",
    "F": "Construction",
    "G": "Services", "H49": "Services", "H50": "Services", "H51": "Services",
    "H52": "Services", "H53": "Services", "I": "Services", "J58T60": "Services",
    "J61": "Services", "J62_63": "Services", "K": "Services", "L": "Services",
    "M": "Services", "N": "Services", "O": "Services", "P": "Services",
    "Q": "Services", "R": "Services", "S": "Services", "T": "Services",
}

SECTOR_COLORS = {
    "Primary":     "#8B4513",
    "Manufacturing": "#2874A6",
    "Utilities":   "#E67E22",
    "Construction": "#E67E22",
    "Services":    "#28A745",
}

# ── Country style helper ──────────────────────────────────────────────────────
def get_country_color(code: str) -> str:
    return COUNTRY_COLORS.get(code, COLORS["light"])

def get_country_style(code: str):
    """Returns (color, linewidth, linestyle, marker)."""
    c = get_country_color(code)
    if code == "THA":
        return c, 2.8, "-", "D"
    elif code in ("CHN", "USA"):
        return c, 2.0, "-", "o"
    elif code in ("DEU", "JPN", "GBR", "KOR"):
        return c, 1.5, "-", "s"
    else:
        return c, 1.2, "--", None

# ── Global matplotlib style (call once at import) ─────────────────────────────
def apply_plot_style() -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman", "DejaVu Serif"],
        "font.size": 14,
        "axes.titlesize": 16,
        "axes.titleweight": "bold",
        "axes.labelsize": 14,
        "xtick.labelsize": 12,
        "ytick.labelsize": 12,
        "legend.fontsize": 12,
        "legend.framealpha": 0.9,
        "legend.edgecolor": "#CCCCCC",
        "figure.titlesize": 18,
        "figure.titleweight": "bold",
        "figure.dpi": 150,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.8,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "grid.linestyle": "--",
        "grid.linewidth": 0.5,
        "lines.linewidth": 2.0,
        "lines.markersize": 6,
        "patch.edgecolor": "white",
    })
    plt.style.use("seaborn-v0_8-whitegrid")
