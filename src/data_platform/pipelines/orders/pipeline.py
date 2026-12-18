from .extract import extract_orders
from .transform import transform_orders
from .load import load_orders
from data_platform.quality.orders import validate_orders
from data_platform.connectors.s3 import create_s3_client

def run_orders_pipeline():
    s3 = create_s3_client()
    df = transform_orders(extract_orders(s3, 'bronze', 'orders/orders.jsonl'))
    validate_orders(df)
    load_orders(s3, df, 'silver', 'orders/orders.parquet')
    return len(df)
