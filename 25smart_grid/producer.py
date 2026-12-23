import argparse
import json
import random
import time
from datetime import datetime, timezone
from uuid import uuid4

from confluent_kafka import Producer

parser = argparse.ArgumentParser(description="Publish sensor events to Kafka")
parser.add_argument("--name", required=True, help="Producer name, e.g. producer-1")
parser.add_argument("--sensor", choices=["temperature", "humidity"], default="temperature")
parser.add_argument("--count", type=int, default=10, help="0 means run continuously")
parser.add_argument("--interval", type=float, default=1.0)
args = parser.parse_args()

producer = Producer({
    "bootstrap.servers": "localhost:9092",
    "client.id": args.name,
    "acks": "all",
    "enable.idempotence": True,
})


def delivery_report(error, message):
    if error:
        print(f"[{args.name}] Delivery failed: {error}")
    else:
        print(
            f"[{args.name}] delivered to {message.topic()} "
            f"partition={message.partition()} offset={message.offset()}"
        )


sent = 0
try:
    while args.count == 0 or sent < args.count:
        if args.sensor == "temperature":
            value = round(random.uniform(18.0, 30.0), 2)
            unit = "C"
        else:
            value = round(random.uniform(30.0, 80.0), 2)
            unit = "%"

        # A stable key keeps events for the same sensor on the same partition.
        sensor_id = f"{args.sensor}-{args.name}"
        event = {
            "event_id": str(uuid4()),
            "producer": args.name,
            "sensor_id": sensor_id,
            "sensor_type": args.sensor,
            "value": value,
            "unit": unit,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }

        producer.produce(
            topic="sensor-readings",
            key=sensor_id,
            value=json.dumps(event),
            callback=delivery_report,
        )
        producer.poll(0)
        print(f"[{args.name}] produced {event}")
        sent += 1
        time.sleep(args.interval)
finally:
    remaining = producer.flush(10)
    if remaining:
        print(f"[{args.name}] WARNING: {remaining} message(s) still pending")
