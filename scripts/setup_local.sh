#!/bin/bash

echo "Setting up local environment..."

echo "Creating Python virtual environment"
python3 -m venv venv

echo "Activating environment"
source venv/bin/activate

echo "Installing dependencies"
pip install -r ingestion/api/requirements.txt
pip install pandas pyspark kafka-python apache-airflow

echo "Setup completed successfully"