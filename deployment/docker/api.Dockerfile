FROM python:3.10-slim

WORKDIR /app

COPY ingestion/api/requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY ingestion/api/ .

CMD ["python", "main.py"]