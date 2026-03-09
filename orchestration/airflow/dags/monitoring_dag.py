from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime


def check_kafka():
    print("Checking Kafka health")


def check_spark():
    print("Checking Spark job status")


def check_api():
    print("Checking API health")


default_args = {
    "owner": "monitoring",
    "start_date": datetime(2024, 1, 1),
}


with DAG(
    dag_id="monitoring_pipeline",
    default_args=default_args,
    schedule_interval="@daily",
    catchup=False,
) as dag:

    kafka_check = PythonOperator(
        task_id="check_kafka",
        python_callable=check_kafka
    )

    spark_check = PythonOperator(
        task_id="check_spark",
        python_callable=check_spark
    )

    api_check = PythonOperator(
        task_id="check_api",
        python_callable=check_api
    )

    kafka_check >> spark_check >> api_check