# Public Health Survey Lakehouse (BRFSS and NHANES)

Medallion (Bronze/Silver/Gold) pipeline with harmonization and data quality checks. Work in progress.

## Run
    docker compose up --build

Expected last message: `OK: Spark + Delta work`

## Data
Download raw files from CDC into `data/raw/`. Data files are not committed.
