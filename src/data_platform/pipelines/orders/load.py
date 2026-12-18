import io

def load_orders(s3, df, bucket, key):
    buffer = io.BytesIO()
    df.to_parquet(buffer, engine='pyarrow', compression='snappy', index=False)
    s3.put_object(Bucket=bucket, Key=key, Body=buffer.getvalue())
