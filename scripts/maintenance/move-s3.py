import boto3

s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:9000",
    aws_access_key_id="minioadmin",
    aws_secret_access_key="minio_local_123"
)

bucket = "bronze"
old_key = "orders.jsonl"
new_key = "orders/orders.jsonl"

# Копируем объект
s3.copy_object(
    Bucket=bucket,
    CopySource={
        "Bucket": bucket,
        "Key": old_key
    },
    Key=new_key
)

# Удаляем исходный объект
s3.delete_object(
    Bucket=bucket,
    Key=old_key
)