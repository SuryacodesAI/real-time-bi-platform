# Real-Time Business Intelligence Data Platform

A modern end-to-end **data engineering platform** that ingests, processes, stores, and visualizes real-time business events.

---

# Architecture

Users / Apps  
↓  
FastAPI Ingestion API  
↓  
Kafka Event Streaming  
↓  
Spark Structured Streaming  
↓  
Processed Data Layer  
↓  
AWS Redshift Data Warehouse  
↓  
dbt Transformations  
↓  
Analytics Dashboards (Tableau / Looker)

---

# Tech Stack

Python  
FastAPI  
Apache Kafka  
Apache Spark  
Airflow  
AWS Redshift  
dbt  
Docker  
Kubernetes  
Terraform  
AWS CDK  
Datadog  

---

# Project Structure


ingestion/ → API + Kafka producers
streaming/ → Spark streaming jobs
warehouse/ → Redshift schemas + loaders
transformations/ → dbt models
orchestration/ → Airflow DAGs
deployment/ → Docker + Kubernetes
infrastructure/ → Terraform + CDK
monitoring/ → Datadog dashboards
analytics/ → BI dashboards


---

# Running Locally

Start services


docker-compose up -d


Run ingestion API


make api


Run Spark streaming job


make spark


---

# Data Pipeline Flow

API → Kafka → Spark → Warehouse → dbt → BI Dashboards

---

# Monitoring

Pipeline health and alerts are monitored using Datadog dashboards.

---

# License

MIT