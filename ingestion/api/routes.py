from fastapi import APIRouter
from pydantic import BaseModel
from producers.kafka_producer import send_event

router = APIRouter()


class Event(BaseModel):
    invoice_no: str
    stock_code: str
    description: str
    quantity: int
    unit_price: float
    customer_id: int
    country: str


@router.post("/events")
def publish_event(event: Event):
    send_event(event.dict())
    return {"status": "success", "message": "Event sent to Kafka"}