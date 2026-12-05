"""A : chargement des fichiers NASA FD001 + calcul de la RUL.
Lance : python src/data.py  (etape DVC 'prepare')"""
import pandas as pd
from config import RAW_DIR, PROCESSED_DIR, COLS, RUL_CAP


def read_raw(name):
    # fichiers .txt sans en-tete, separes par des espaces
    return pd.read_csv(RAW_DIR / name, sep=r"\s+", header=None, names=COLS)


def add_rul(df, cap=RUL_CAP):
    """RUL = (dernier cycle du moteur) - (cycle courant)."""
    max_cycle = df.groupby("unit_nr")["time_cycles"].transform("max")
    rul = max_cycle - df["time_cycles"]
    if cap is not None:
        rul = rul.clip(upper=cap)
    return df.assign(RUL=rul)


def build_test_last(cap=RUL_CAP):
    """Derniere ligne de chaque moteur du test + RUL reel (RUL_FD001.txt)."""
    test = read_raw("test_FD001.txt")
    last = test.sort_values("time_cycles").groupby("unit_nr").tail(1).sort_values("unit_nr")
    true_rul = pd.read_csv(RAW_DIR / "RUL_FD001.txt", header=None, names=["RUL"])["RUL"]
    last = last.reset_index(drop=True)
    last["RUL"] = true_rul.values
    if cap is not None:
        last["RUL"] = last["RUL"].clip(upper=cap)
    return last


def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    train = add_rul(read_raw("train_FD001.txt"))
    test_last = build_test_last()
    train.to_csv(PROCESSED_DIR / "train.csv", index=False)
    test_last.to_csv(PROCESSED_DIR / "test_last.csv", index=False)
    print("train:", train.shape, "| test_last:", test_last.shape)


if __name__ == "__main__":
    main()
