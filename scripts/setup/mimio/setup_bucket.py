
import logging
import os

import boto3
from botocore.config import Config
from dotenv import load_dotenv


load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logger = logging.getLogger(__name__)


BUCKETS = [
    "bronze",
    "silver",
    "gold",
    "warehouse",
    "quarantine",
    "documents",
    "backups",
    "temp",
    "bronze-test",
    "silver-test"
]


def create_s3_client():
    return boto3.client(
        "s3",
        endpoint_url=os.getenv(
            "S3_ENDPOINT", "http://localhost:9000"
        ),
        aws_access_key_id=os.getenv(
            "MINIO_ROOT_USER", "minioadmin"
        ),
        aws_secret_access_key=os.environ[
            "MINIO_ROOT_PASSWORD"
        ],
        region_name="us-east-1",
        config=Config(
            s3={"addressing_style": "path"}
        )
    )


def create_buckets():
    s3 = create_s3_client()

    response = s3.list_buckets()

    existing_buckets = {
        bucket["Name"]
        for bucket in response["Buckets"]
    }

    created = 0
    skipped = 0

    for bucket in BUCKETS:

        if bucket in existing_buckets:
            logger.info(
                "Bucket already exists: %s", bucket
            )
            skipped += 1
            continue

        s3.create_bucket(Bucket=bucket)

        logger.info("Bucket created: %s", bucket)
        created += 1

    logger.info(
        "Completed. Created: %s, Skipped: %s",
        created,
        skipped
    )


if __name__ == "__main__":
    create_buckets()
