from fastapi import FastAPI
from routes import router

app = FastAPI(
    title="Real-Time BI Ingestion API",
    description="API for streaming events to Kafka",
    version="1.0"
)

app.include_router(router)


@app.get("/")
def health_check():
    return {"status": "API running"}