from delta import configure_spark_with_delta_pip
from pyspark.sql import SparkSession, functions as F

builder = (SparkSession.builder.appName("silver").master("local[2]")
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog"))
spark = configure_spark_with_delta_pip(builder).getOrCreate()

def read(name):
    return spark.read.format("delta").load(f"data/bronze/{name}")

def label(cols):
    yes = F.greatest(*[(F.col(c) == 1).cast("int") for c in cols]) if len(cols) > 1 else (F.col(cols[0]) == 1).cast("int")
    all_no = F.lit(True)
    for c in cols:
        all_no = all_no & (F.col(c) == 2)
    return F.when(yes == 1, 1).when(all_no, 0)   # otherwise unknown (null)

keep = ["SEQN", "RIDAGEYR", "RIAGENDR", "WTINT2YR", "WTMEC2YR", "SDMVSTRA", "SDMVPSU"]
cycles = {
    "j": {"copd_any": ["MCQ160G", "MCQ160K", "MCQ160O"],
          "copd_o_only": ["MCQ160O"],
          "copd_gk_only": ["MCQ160G", "MCQ160K"]},
    "l": {"copd_any": ["MCQ160P"]},
}

cycles["h"] = cycles["i"] = cycles["j"]
for cyc, defs in cycles.items():
    df = (read(f"demo_{cyc}").select(keep)
          .join(read(f"mcq_{cyc}").drop("source_file", "source_sha256", "ingested_at"), "SEQN", "left")
          .filter(F.col("RIDAGEYR") >= 20))
    for name, cols in defs.items():
        df = df.withColumn(name, label(cols))
    out = df.select(keep + list(defs))
    out.write.format("delta").mode("overwrite").option("overwriteSchema", "true").save(f"data/silver/nhanes_copd_{cyc}")
    print("CYCLE", cyc, "rows", out.count(), {n: out.filter(F.col(n) == 1).count() for n in defs})

spark.stop()
