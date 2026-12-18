import pandas as pd
import io

def extract_orders(s3, bucket, key):
    with s3.get_object(Bucket=bucket, Key=key)['Body'] as body:
        return pd.read_json(io.BytesIO(body.read()), lines=True)
