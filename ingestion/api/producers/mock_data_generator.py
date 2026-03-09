import time
import random
from kafka_producer import send_event


products = [
    "WHITE HANGING HEART T-LIGHT HOLDER",
    "REGENCY CAKESTAND 3 TIER",
    "JUMBO BAG RED RETROSPOT"
]

countries = [
    "United Kingdom",
    "France",
    "Germany",
    "Netherlands"
]


def generate_event():
    return {
        "invoice_no": str(random.randint(100000, 999999)),
        "stock_code": str(random.randint(10000, 99999)),
        "description": random.choice(products),
        "quantity": random.randint(1, 10),
        "unit_price": round(random.uniform(1.0, 20.0), 2),
        "customer_id": random.randint(10000, 20000),
        "country": random.choice(countries),
    }


if __name__ == "__main__":

    while True:
        event = generate_event()
        send_event(event)

        print("Sent event:", event)

        time.sleep(2)