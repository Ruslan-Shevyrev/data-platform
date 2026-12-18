import io
import logging

import boto3
import pandas as pd

from botocore.config import Config


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

logger = logging.getLogger(__name__)

s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:9000",
    aws_access_key_id="minioadmin",
    aws_secret_access_key="minio_local_123",
    region_name="us-east-1",
    config=Config(
        s3={"addressing_style": "path"}
    )
)


def extract():
    response = s3.get_object(
        Bucket="bronze",
        Key="orders/orders.jsonl"
    )

    with response["Body"] as body:
        df = pd.read_json(
            io.BytesIO(body.read()),
            lines=True
        )

    logger.info("Extracted rows: %s", len(df))

    return df


def transform(df):
    df = df.drop_duplicates(
        subset=["order_id"]
    )

    df = df[
        (df["quantity"] > 0)
        & (df["unit_price"] >= 0)
    ].copy()

    df["order_date"] = pd.to_datetime(
        df["order_date"],
        utc=True
    )

    df["total_amount"] = (
        df["quantity"] * df["unit_price"]
    ).round(2)

    logger.info("Transformed rows: %s", len(df))

    return df


def load(df):
    buffer = io.BytesIO()

    df.to_parquet(
        buffer,
        engine="pyarrow",
        compression="snappy",
        index=False
    )

    s3.put_object(
        Bucket="silver",
        Key="orders/orders.parquet",
        Body=buffer.getvalue(),
        ContentType="application/octet-stream"
    )

    logger.info("Parquet uploaded successfully")


def main():
    df = extract()
    df = transform(df)
    load(df)


if __name__ == "__main__":
    main()