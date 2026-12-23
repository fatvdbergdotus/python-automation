import json
import time

from confluent_kafka import Producer

producer = Producer({"bootstrap.servers": "localhost:9092"})


def delivery_report(error, message):
    if error:
        print(f"Delivery failed: {error}")
    else:
        print(
            f"Delivered to {message.topic()} "
            f"[partition {message.partition()}] at offset {message.offset()}"
        )


for number in range(10):
    event = {
        "sensor_id": "sensor_01",
        "temperature": 20 + number,
    }

    producer.produce(
        topic="temperature",
        key=event["sensor_id"],
        value=json.dumps(event),
        callback=delivery_report,
    )
    producer.poll(0)
    print("Produced:", event)
    time.sleep(1)

remaining = producer.flush(10)
if remaining:
    print(f"Warning: {remaining} message(s) were not delivered.")
