from confluent_kafka.admin import AdminClient, NewTopic

BOOTSTRAP_SERVERS = "localhost:9092"
TOPIC = "sensor-readings"
PARTITIONS = 3

admin = AdminClient({"bootstrap.servers": BOOTSTRAP_SERVERS})
future = admin.create_topics([
    NewTopic(TOPIC, num_partitions=PARTITIONS, replication_factor=1)
])[TOPIC]

try:
    future.result()
    print(f"Created topic '{TOPIC}' with {PARTITIONS} partitions.")
except Exception as error:
    if "TOPIC_ALREADY_EXISTS" in str(error):
        print(f"Topic '{TOPIC}' already exists.")
    else:
        raise
