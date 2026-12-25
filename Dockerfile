FROM python:3.11-slim-bookworm
RUN apt-get update && apt-get install -y --no-install-recommends openjdk-17-jre-headless procps && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# download the Delta jars once, at build time
RUN python -c "from pyspark.sql import SparkSession; from delta import configure_spark_with_delta_pip as c; c(SparkSession.builder).getOrCreate().stop()"
