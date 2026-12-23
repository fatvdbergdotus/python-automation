import json, logging
from confluent_kafka import Producer
from app.config import get_settings

log = logging.getLogger(__name__)

class EnergyProducer:
    def __init__(self):
        s = get_settings()
        self.topic = s.kafka_topic
        self.client = Producer({"bootstrap.servers": s.kafka_bootstrap_servers,
            "client.id": "smart-meter-simulator", "acks": "all",
            "enable.idempotence": True, "retries": 10,
            "delivery.timeout.ms": 120000, "compression.type": "snappy"})

    def publish(self, event):
        self.client.produce(self.topic, key=event["meter_id"],
            value=json.dumps(event), on_delivery=self.delivery_report)
        self.client.poll(0)

    @staticmethod
    def delivery_report(error, message):
        if error:
            log.error("Delivery failed: %s", error)
        else:
            log.info("Delivered topic=%s partition=%s offset=%s",
                message.topic(), message.partition(), message.offset())

    def close(self):
        remaining = self.client.flush(10)
        if remaining:
            log.warning("%s messages remain undelivered", remaining)
