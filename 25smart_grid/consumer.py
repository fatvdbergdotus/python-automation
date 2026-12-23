import argparse
import json

from confluent_kafka import Consumer

parser = argparse.ArgumentParser(description="Consume sensor events from Kafka")
parser.add_argument("--name", required=True, help="Consumer instance name")
parser.add_argument(
    "--group",
    default="sensor-workers",
    help="Consumers with the same group share partitions; different groups each get all events",
)
args = parser.parse_args()

consumer = Consumer({
    "bootstrap.servers": "localhost:9092",
    "client.id": args.name,
    "group.id": args.group,
    "auto.offset.reset": "earliest",
    "enable.auto.commit": True,
})

consumer.subscribe(["sensor-readings"])
print(f"[{args.name}] listening in group '{args.group}' (Ctrl+C to stop)")

try:
    while True:
        message = consumer.poll(1.0)
        if message is None:
            continue
        if message.error():
            print(f"[{args.name}] Kafka error: {message.error()}")
            continue

        event = json.loads(message.value().decode("utf-8"))
        print(
            f"[{args.name}] received producer={event['producer']} "
            f"sensor={event['sensor_id']} value={event['value']}{event['unit']} "
            f"partition={message.partition()} offset={message.offset()}"
        )
except KeyboardInterrupt:
    print(f"\n[{args.name}] stopping")
finally:
    consumer.close()
