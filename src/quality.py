import pandas as pd
from delta import configure_spark_with_delta_pip
from pyspark.sql import SparkSession

builder = (SparkSession.builder.appName("quality").master("local[2]")
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog"))
spark = configure_spark_with_delta_pip(builder).getOrCreate()


def read(path):
    return spark.read.format("delta").load(path).toPandas()


CODEBOOK = {"j": ["MCQ160G", "MCQ160K", "MCQ160O"], "l": ["MCQ160P"]}
CODEBOOK["h"] = CODEBOOK["i"] = CODEBOOK["j"]
L2_MAX_CHANGE = 0.50  # fixed before looking at results


def prevalence(d, col):
    k = d[d[col].notna()]
    return (k[col] * k.WTINT2YR).sum() / k.WTINT2YR.sum()


silver = {c: read(f"data/silver/nhanes_copd_{c}") for c in CODEBOOK}
reference = prevalence(silver["l"], "copd_any")
rows = []
for cyc, items in CODEBOOK.items():
    raw = read(f"data/bronze/mcq_{cyc}")[["SEQN"] + items]
    d = silver[cyc].merge(raw, on="SEQN", how="left")
    said_yes = (d[items] == 1).any(axis=1)
    for col in [c for c in silver[cyc] if c.startswith("copd_")]:
        l1 = d[col].dropna().isin([0, 1]).all()
        p = prevalence(d, col)
        change = abs(p - reference) / reference
        missed = int(((d[col] == 0) & said_yes).sum())
        rows.append({"cycle": cyc, "definition": col, "weighted_prev_pct": round(100 * p, 1),
                     "L1": "PASS" if l1 else "FAIL",
                     "L2": "PASS" if change <= L2_MAX_CHANGE else "FAIL",
                     "L3_missed_cases": missed,
                     "L3": "PASS" if missed == 0 else "FAIL"})

report = pd.DataFrame(rows)
report.to_csv("docs/quality_report.csv", index=False)
print(report.to_string(index=False))
spark.stop()
