from data_platform.connectors.duckdb import connect
with connect() as con:
    con.sql("SELECT * FROM read_parquet('s3://silver/orders/orders.parquet') LIMIT 10").show()
