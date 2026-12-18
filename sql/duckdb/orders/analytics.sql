SELECT category, currency, COUNT(*) AS orders_count, SUM(total_amount) AS revenue FROM read_parquet('s3://silver/orders/orders.parquet') WHERE payment_status = 'paid' GROUP BY category, currency;
