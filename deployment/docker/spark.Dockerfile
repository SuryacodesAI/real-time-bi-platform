FROM bitnami/spark:3.5

USER root

RUN pip install pyspark pandas

WORKDIR /app

COPY streaming/spark_jobs /app