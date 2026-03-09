# Local Setup Guide

This guide explains how to run the Real-Time BI Platform locally.

---

## Prerequisites

Install the following tools:

* Python 3.10+
* Docker
* Git
* Kubernetes (Minikube or Kind)

---

## Clone the Repository

```bash
git clone https://github.com/your-username/real-time-bi-platform.git
cd real-time-bi-platform
```

---

## Install Python Dependencies

```bash
pip install -r analytics/requirements.txt
```

---

## Start Docker Services

```bash
docker-compose up -d
```

---

## Initialize Airflow

```bash
airflow db init
```

Start Airflow services:

```bash
airflow scheduler
airflow webserver
```

Access the Airflow UI:

http://localhost:8080

---

## Start the Ingestion API

```bash
python ingestion/api/main.py
```

The API will run at:

http://localhost:8000

---

## Run Spark Streaming Job

```bash
spark-submit streaming/spark_jobs/stream_processor.py
```

---

## Project Data Flow

Raw Data → Kafka → Spark Processing → Data Warehouse → dbt Models → Analytics Dashboards
