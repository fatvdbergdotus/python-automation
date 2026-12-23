import json

from confluent_kafka import Consumer

consumer = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "temperature-consumers",
    "auto.offset.reset": "earliest",
})

consumer.subscribe(["temperature"])
print("Waiting for messages... Press Ctrl+C to stop.")

try:
    while True:
        message = consumer.poll(1.0)

        if message is None:
            continue

        if message.error():
            print("Kafka error:", message.error())
            continue

        event = json.loads(message.value().decode("utf-8"))
        print(
            f"Received key={message.key().decode('utf-8')}: {event}"
        )

except KeyboardInterrupt:
    print("\nStopping consumer...")

finally:
    consumer.close()
