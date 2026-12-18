from datetime import datetime, timezone, timedelta
from airflow.decorators import dag, task

@dag(dag_id='orders_etl', start_date=datetime(2026, 12, 18, tzinfo=timezone.utc), schedule=None, catchup=False, max_active_runs=1, default_args={'retries': 2, 'retry_delay': timedelta(minutes=1)}, tags=['orders', 'etl'])
def orders_etl():
    @task
    def process():
        from data_platform.pipelines.orders.pipeline import run_orders_pipeline
        return run_orders_pipeline()
    process()

orders_etl()
