#!/bin/bash

echo "Stopping services..."

echo "Stopping Docker services"
docker-compose down

echo "Stopping Airflow"
pkill -f airflow

echo "Stopping API"
pkill -f uvicorn

echo "All services stopped"