import os
import duckdb

def connect():
    con = duckdb.connect()
    con.execute('INSTALL httpfs')
    con.execute('LOAD httpfs')
    def literal(value):
        return "'" + value.replace("'", "''") + "'"
    endpoint = os.getenv('S3_ENDPOINT', 'http://localhost:9000').removeprefix('http://')
    key = literal(os.getenv('S3_ACCESS_KEY', 'minioadmin'))
    secret = literal(os.getenv('S3_SECRET_KEY', 'minio_local_123'))
    con.execute(f"CREATE SECRET minio (TYPE S3, KEY_ID {key}, SECRET {secret}, REGION 'us-east-1', ENDPOINT {literal(endpoint)}, URL_STYLE 'path', USE_SSL false)")
    con.execute("SET memory_limit='1GB'")
    con.execute('SET threads=2')
    return con
