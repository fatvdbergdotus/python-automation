import json, logging, time
from confluent_kafka import Consumer, Producer
from pydantic import ValidationError
from app.config import get_settings
from app.database import initialize_database, save_reading
from app.domain import MeterReading
from app.kafka_topics import ensure_topics
from app.logging_config import configure_logging
from app.processor import EnergyProcessor
from app.metrics import MESSAGES_PROCESSED, MESSAGES_INVALID, MESSAGES_DUPLICATE

log = logging.getLogger(__name__)

class AlertPublisher:
    def __init__(self):
        s = get_settings()
        self.topic = s.kafka_alert_topic
        self.producer = Producer({"bootstrap.servers": s.kafka_bootstrap_servers,
                                  "enable.idempotence": True, "acks": "all"})
    def __call__(self, alert):
        self.producer.produce(self.topic, key=alert["station_id"],
                              value=json.dumps(alert))
        self.producer.flush(5)

def run():
    configure_logging(get_settings().log_level)
    s = get_settings()
    ensure_topics()
    initialize_database()
    consumer = Consumer({"bootstrap.servers": s.kafka_bootstrap_servers,
        "group.id": s.kafka_group_id, "client.id": "grid-processor",
        "auto.offset.reset": "earliest", "enable.auto.commit": False,
        "enable.auto.offset.store": False, "max.poll.interval.ms": 300000})
    consumer.subscribe([s.kafka_topic])
    processor = EnergyProcessor(AlertPublisher())
    log.info("Consumer started group=%s topic=%s", s.kafka_group_id, s.kafka_topic)
    try:
        while True:
            msg = consumer.poll(1.0)
            if msg is None:
                continue
            if msg.error():
                log.error("Kafka error: %s", msg.error())
                continue
            try:
                raw = json.loads(msg.value().decode("utf-8"))
                reading = MeterReading.model_validate(raw)
                processor.process(reading)
                if save_reading(reading):
                    MESSAGES_PROCESSED.inc()
                else:
                    MESSAGES_DUPLICATE.inc()
                consumer.commit(message=msg, asynchronous=False)
            except (ValidationError, json.JSONDecodeError, UnicodeDecodeError) as exc:
                MESSAGES_INVALID.inc()
                log.exception("Invalid event; routing to DLQ")
                dlq = {"original_value": msg.value().decode("utf-8", "replace"),
                    "error": str(exc), "source_topic": msg.topic(),
                    "source_partition": msg.partition(), "source_offset": msg.offset()}
                p = Producer({"bootstrap.servers": s.kafka_bootstrap_servers,
                              "enable.idempotence": True, "acks": "all"})
                p.produce(s.kafka_dlq_topic, key=msg.key(), value=json.dumps(dlq))
                if p.flush(10):
                    raise RuntimeError("DLQ delivery did not complete")
                consumer.commit(message=msg, asynchronous=False)
            except Exception:
                # Stop the consumer rather than advancing to later offsets in this
                # partition. A supervisor can restart it; Kafka will redeliver.
                log.exception("Infrastructure/processing failure; stopping without commit")
                raise
    except KeyboardInterrupt:
        log.info("Shutdown requested")
    finally:
        consumer.close()

if __name__ == "__main__":
    run()
