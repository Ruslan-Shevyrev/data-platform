COPY (SELECT * REPLACE (ROUND(quantity * unit_price, 2) AS total_amount)
FROM read_json_auto('s3://bronze/orders/orders.jsonl', format='newline_delimited')
WHERE quantity > 0 AND unit_price >= 0 AND order_id IS NOT NULL
QUALIFY ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY order_date DESC) = 1)
TO 's3://silver/orders_duckdb/orders.parquet' (FORMAT PARQUET, COMPRESSION SNAPPY);
