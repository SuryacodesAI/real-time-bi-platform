from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime


def extract():
    print("Extracting data from Kafka")


def transform():
    print("Transforming data with Spark")


def load():
    print("Loading data into warehouse")


default_args = {
    "owner": "data-engineering",
    "start_date": datetime(2024, 1, 1),
}


with DAG(
    dag_id="etl_pipeline",
    default_args=default_args,
    schedule_interval="@hourly",
    catchup=False,
) as dag:

    extract_task = PythonOperator(
        task_id="extract_data",
        python_callable=extract
    )

    transform_task = PythonOperator(
        task_id="transform_data",
        python_callable=transform
    )

    load_task = PythonOperator(
        task_id="load_data",
        python_callable=load
    )

    extract_task >> transform_task >> load_task