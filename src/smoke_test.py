from delta import configure_spark_with_delta_pip
from pyspark.sql import SparkSession

builder = (SparkSession.builder.appName("smoke").master("local[2]")
    .config("spark.driver.memory", "2g")
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog"))
spark = configure_spark_with_delta_pip(builder).getOrCreate()
spark.range(5).write.format("delta").mode("overwrite").save("/tmp/smoke")
assert spark.read.format("delta").load("/tmp/smoke").count() == 5
print("OK: Spark + Delta work")
spark.stop()
