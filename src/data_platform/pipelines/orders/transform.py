import pandas as pd

def transform_orders(df):
    df = df.drop_duplicates(subset=['order_id'])
    df = df[(df['quantity'] > 0) & (df['unit_price'] >= 0) & df['order_id'].notna()].copy()
    df['order_date'] = pd.to_datetime(df['order_date'], utc=True)
    df['total_amount'] = (df['quantity'] * df['unit_price']).round(2)
    return df
