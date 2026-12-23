from confluent_kafka.admin import AdminClient, NewTopic
from app.config import get_settings

def ensure_topics():
    s = get_settings()
    admin = AdminClient({"bootstrap.servers": s.kafka_bootstrap_servers})
    topics = [NewTopic(name, num_partitions=3, replication_factor=1)
              for name in (s.kafka_topic, s.kafka_dlq_topic, s.kafka_alert_topic)]
    for name, future in admin.create_topics(topics).items():
        try:
            future.result()
        except Exception as exc:
            if "TOPIC_ALREADY_EXISTS" not in str(exc):
                raise RuntimeError(f"Topic creation failed for {name}: {exc}") from exc
