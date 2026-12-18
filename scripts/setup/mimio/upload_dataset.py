
import argparse
import logging
import os
from pathlib import Path

import boto3
from botocore.config import Config
from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[3]

load_dotenv(PROJECT_ROOT / ".env")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logger = logging.getLogger(__name__)


def create_s3_client():
    return boto3.client(
        "s3",
        endpoint_url=os.getenv(
            "S3_ENDPOINT", "http://localhost:9000"
        ),
        aws_access_key_id=os.environ["MINIO_ROOT_USER"],
        aws_secret_access_key=os.environ["MINIO_ROOT_PASSWORD"],
        region_name="us-east-1",
        config=Config(
            s3={"addressing_style": "path"}
        )
    )


def upload_dataset(file_path, bucket, object_key):
    file_path = Path(file_path)

    if not file_path.is_absolute():
        file_path = PROJECT_ROOT / file_path

    if not file_path.is_file():
        raise FileNotFoundError(file_path)

    s3 = create_s3_client()

    logger.info("Source: %s", file_path)
    logger.info("Target: s3://%s/%s", bucket, object_key)
    logger.info("File size: %s bytes", file_path.stat().st_size)

    s3.upload_file(
        Filename=str(file_path),
        Bucket=bucket,
        Key=object_key
    )

    response = s3.head_object(
        Bucket=bucket,
        Key=object_key
    )

    if response["ContentLength"] != file_path.stat().st_size:
        raise RuntimeError("Uploaded file size mismatch")

    logger.info("Upload completed successfully")


def main():
    parser = argparse.ArgumentParser(
        description="Upload dataset to MinIO"
    )

    parser.add_argument("--file", required=True)
    parser.add_argument("--bucket", required=True)
    parser.add_argument("--key", required=True)

    args = parser.parse_args()

    upload_dataset(
        file_path=args.file,
        bucket=args.bucket,
        object_key=args.key
    )


if __name__ == "__main__":
    main()
