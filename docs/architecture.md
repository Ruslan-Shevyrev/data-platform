# Architecture
Airflow orchestrates JSONL → Pandas → Parquet in MinIO. DuckDB queries Parquet. Trino, Lakekeeper, Iceberg and dbt are future stages.
