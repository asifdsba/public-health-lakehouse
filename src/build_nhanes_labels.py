"""Build NHANES COPD labels (age 20+) from raw DEMO and MCQ XPT files.
Usage: python build_nhanes_labels.py <xpt_folder> <out_folder>"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

ITEMS = {"J": ["MCQ160G", "MCQ160K", "MCQ160O"], "L": ["MCQ160P"]}
KEEP = ["SEQN", "RIDAGEYR", "RIAGENDR", "RIDSTATR", "WTINT2YR", "WTMEC2YR", "SDMVSTRA", "SDMVPSU"]

def read(folder, name):
    p = next(p for p in Path(folder).iterdir() if p.name.lower() == f"{name}.xpt".lower())
    return pd.read_sas(p, format="xport")

for cycle, items in ITEMS.items():
    d = read(sys.argv[1], f"DEMO_{cycle}")[KEEP].merge(
        read(sys.argv[1], f"MCQ_{cycle}")[["SEQN"] + items], on="SEQN", how="left", validate="1:1")
    d = d[d.RIDAGEYR >= 20].copy()
    q = d[items]
    d["had_copd"] = np.nan
    d.loc[(q == 2).all(axis=1), "had_copd"] = 0      # "no" to every item
    d.loc[(q == 1).any(axis=1), "had_copd"] = 1      # "yes" to any item
    d["SEQN"] = d.SEQN.astype(int)
    out = Path(sys.argv[2]) / f"nhanes_{cycle}_copd_labels.csv"
    d.drop(columns=items).to_csv(out, index=False)
    print(cycle, d.had_copd.value_counts(dropna=False).to_dict(), "->", out.name)
