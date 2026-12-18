def validate_orders(df):
    if df.empty or not df['order_id'].is_unique or df['order_id'].isna().any():
        raise ValueError('Invalid order dataset')
    if df['total_amount'].isna().any() or (df['total_amount'] < 0).any():
        raise ValueError('Invalid order amount')
