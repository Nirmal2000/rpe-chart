"""Tiny helper for rpe_chart.csv (percent of 1RM by reps and RPE)."""
import csv
from pathlib import Path

_rows = list(csv.DictReader(open(Path(__file__).with_name("rpe_chart.csv"))))


def pct(reps: int, rpe_col: str) -> float:
    """Percent of 1RM for reps (1-12) at an RPE column like 'rpe_8' or 'rpe_7_5'."""
    return float(_rows[reps - 1][rpe_col])


def e1rm(weight: float, reps: int, rpe_col: str) -> float:
    return weight / (pct(reps, rpe_col) / 100)


def load_for(e1rm_value: float, reps: int, rpe_col: str) -> float:
    return e1rm_value * pct(reps, rpe_col) / 100


if __name__ == "__main__":
    e = e1rm(225, 5, "rpe_8")
    print(round(e), round(load_for(e, 5, "rpe_7_5")))
