from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

from scripts.api_extract import extract_comments
from scripts.transform import transform_comments
from scripts.load import load_to_db

def run_pipeline():
    df = extract_comments()
    df = transform_comments(df)
    load_to_db(df)

with DAG(
    dag_id="api_incremental_etl",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False
) as dag:

    run = PythonOperator(
        task_id="run_api_etl",
        python_callable=run_pipeline
    )
