import os
import boto3
from botocore.config import Config

def create_s3_client(endpoint=None, access_key=None, secret_key=None):
    return boto3.client('s3', endpoint_url=endpoint or os.getenv('S3_ENDPOINT', 'http://localhost:9000'), aws_access_key_id=access_key or os.getenv('S3_ACCESS_KEY', 'minioadmin'), aws_secret_access_key=secret_key or os.getenv('S3_SECRET_KEY', 'minio_local_123'), region_name='us-east-1', config=Config(s3={'addressing_style': 'path'}))
