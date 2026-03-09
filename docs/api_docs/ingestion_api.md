# Ingestion API Documentation

## Overview

The Ingestion API receives event data and sends it to the Kafka streaming pipeline.

It simulates real-world event ingestion from systems such as:

* E-commerce applications
* Mobile apps
* Web analytics platforms

The API publishes events into Kafka topics for real-time processing.

---

## Base URL

http://localhost:8000

---

## Endpoint

### POST /events

This endpoint receives event data and publishes it to Kafka.

---

## Request Example

```json
{
  "invoice_no": "536365",
  "stock_code": "85123A",
  "description": "WHITE HANGING HEART T-LIGHT HOLDER",
  "quantity": 6,
  "unit_price": 2.55,
  "customer_id": 17850,
  "country": "United Kingdom"
}
```

---

## Successful Response

```json
{
  "status": "success",
  "message": "Event sent to Kafka"
}
```

---

## Error Response

```json
{
  "status": "error",
  "message": "Invalid request payload"
}
```

---

## Data Pipeline Flow

Ingestion API → Kafka → Spark Streaming → Data Warehouse → BI Dashboards
