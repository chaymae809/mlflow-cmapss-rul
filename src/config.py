from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
FIG_DIR = ROOT / "reports" / "figures"

SEED = 42
RUL_CAP = 125  # plafond de RUL ; mettre None pour désactiver (a decider avec B)

COLS = (["unit_nr", "time_cycles"]
        + [f"setting_{i}" for i in range(1, 4)]
        + [f"s_{i}" for i in range(1, 22)])
