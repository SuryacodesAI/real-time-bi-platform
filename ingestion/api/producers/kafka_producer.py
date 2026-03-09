from kafka import KafkaProducer
import json

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

TOPIC_NAME = "sales_events"


def send_event(event):
    producer.send(TOPIC_NAME, event)
    producer.flush()