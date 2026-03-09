setup:
	bash scripts/setup_local.sh

start:
	bash scripts/start_services.sh

stop:
	bash scripts/stop_services.sh

reset:
	bash scripts/reset_pipeline.sh

spark:
	spark-submit streaming/spark_jobs/stream_processor.py

api:
	cd ingestion/api && uvicorn main:app --reload