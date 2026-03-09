FROM apache/airflow:2.7.1

USER root

RUN pip install pandas numpy psycopg2-binary

USER airflow

COPY orchestration/airflow/dags /opt/airflow/dags