#!/bin/bash

echo "Starting services..."

echo "Starting Kafka"
docker-compose up -d kafka

echo "Starting Airflow"
airflow scheduler &
airflow webserver &

echo "Starting Ingestion API"
cd ingestion/api
uvicorn main:app --reload &

echo "Services started successfully"