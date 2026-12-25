import hashlib
from pathlib import Path
import pandas as pd
from delta import configure_spark_with_delta_pip
from pyspark.sql import SparkSession, functions as F

builder = (SparkSession.builder.appName("bronze").master("local[2]")
    .config("spark.driver.memory", "2g")
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog"))
spark = configure_spark_with_delta_pip(builder).getOrCreate()

files = [p for p in Path("data/raw").iterdir() if p.suffix.lower() == ".xpt"]
assert files, "No XPT file in data/raw"

for p in sorted(files):
    df = pd.read_sas(p, format="xport")
    for c in df.select_dtypes(object):
        df[c] = df[c].str.decode("utf-8")
    sdf = (spark.createDataFrame(df)
        .withColumn("source_file", F.lit(p.name))
        .withColumn("source_sha256", F.lit(hashlib.sha256(p.read_bytes()).hexdigest()))
        .withColumn("ingested_at", F.current_timestamp()))
    out = f"data/bronze/{p.stem.lower()}"
    sdf.write.format("delta").mode("overwrite").save(out)
    n = spark.read.format("delta").load(out).count()
    assert n == len(df), f"Row mismatch: {p.name}"
    print(f"OK {p.name}: {n} rows, {len(df.columns)} columns")

spark.stop()
