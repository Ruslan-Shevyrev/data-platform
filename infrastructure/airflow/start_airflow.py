import os
from pathlib import Path
import psycopg2
from sqlalchemy.engine import URL

user = os.environ['POSTGRES_USER']
password = os.environ['POSTGRES_PASSWORD']
conn = psycopg2.connect(host='postgres', dbname=os.environ['POSTGRES_DB'], user=user, password=password)
conn.autocommit = True
try:
    with conn.cursor() as cur:
        cur.execute("SELECT 1 FROM pg_database WHERE datname = 'airflow_metadata'")
        if cur.fetchone() is None:
            cur.execute('CREATE DATABASE airflow_metadata')
finally:
    conn.close()
os.environ['AIRFLOW__DATABASE__SQL_ALCHEMY_CONN'] = URL.create('postgresql+psycopg2', username=user, password=password, host='postgres', port=5432, database='airflow_metadata').render_as_string(hide_password=False)
Path('/opt/airflow/airflow-webserver.pid').unlink(missing_ok=True)
os.execvp('airflow', ['airflow', 'standalone'])
