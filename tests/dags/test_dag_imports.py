from pathlib import Path
from airflow.models import DagBag

def test_dag_imports():
    bag = DagBag(dag_folder=str(Path(__file__).resolve().parents[2] / 'dags'), include_examples=False)
    assert not bag.import_errors
    assert 'orders_etl' in bag.dags
