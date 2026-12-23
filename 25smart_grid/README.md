# Kafka: Multiple Producers and Consumers (Python)

This example demonstrates two or more independent producers publishing to one Kafka topic, and multiple consumers sharing work through a consumer group.

## Architecture

```text
Producer 1 (temperature) ----+
                             |
Producer 2 (humidity) -------+--> Kafka topic: sensor-readings
                             |       Partition 0
Producer 3 (temperature) ----+       Partition 1
                                     Partition 2
                                         |
                                  Consumer group
                                   /           \
                              Consumer 1    Consumer 2
```

## 1. Start Kafka

Requirements: Docker Desktop and Python 3.10+.

```powershell
docker compose up -d
docker compose ps
```

## 2. Install Python dependencies

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## 3. Create a topic with three partitions

Run once:

```powershell
python create_topic.py
```

Three partitions allow Kafka to distribute work across up to three consumers in the same group.

## 4. Start two consumers

Open two separate terminals in the project directory. Activate `.venv` in each.

Terminal 1:
```powershell
python consumer.py --name consumer-1
```

Terminal 2:
```powershell
python consumer.py --name consumer-2
```

Both use the same group ID (`sensor-workers`). Kafka assigns partitions between them. Each message is processed by only one consumer in that group.

## 5. Start multiple producers

Open more terminals. Activate `.venv` in each.

Terminal 3:
```powershell
python producer.py --name producer-1 --sensor temperature --count 20
```

Terminal 4:
```powershell
python producer.py --name producer-2 --sensor humidity --count 20
```

Terminal 5 (optional):
```powershell
python producer.py --name producer-3 --sensor temperature --count 20
```

The producers independently publish events to the same topic.

## 6. Important: consumer groups

### Load balancing (same group)

```powershell
python consumer.py --name consumer-1 --group sensor-workers
python consumer.py --name consumer-2 --group sensor-workers
```

The two consumers share the topic's partitions. A partition is assigned to at most one consumer in a group at a time. With three partitions and two consumers, one consumer normally receives two partitions and the other receives one.

### Broadcast (different groups)

Start another consumer with a different group ID:

```powershell
python consumer.py --name analytics-consumer --group analytics
```

The `analytics` group receives its own copy of all topic events, independently of `sensor-workers`.

## 7. Inspect topic and consumer group

```powershell
docker compose exec kafka /opt/kafka/bin/kafka-topics.sh --bootstrap-server localhost:9092 --describe --topic sensor-readings
docker compose exec kafka /opt/kafka/bin/kafka-consumer-groups.sh --bootstrap-server localhost:9092 --describe --group sensor-workers
```

## Concepts demonstrated

- Multiple independent producers
- Multiple consumers
- Topics and partitions
- Message keys and per-key partition affinity
- Consumer groups and partition assignment
- Load balancing vs broadcast using separate groups
- Producer acknowledgements and idempotence
- Delivery callbacks and JSON serialization

## Notes

- A consumer group cannot actively use more consumers than the topic has partitions. Extra consumers remain idle.
- Ordering is guaranteed within a partition, not across the whole topic.
- Messages with the same key are normally routed to the same partition, preserving their partition order.
- `auto.offset.reset=earliest` is used only when a group has no committed offset. To replay from the beginning, use a new group ID.
- This is a local single-broker development setup with replication factor 1, not a highly available production cluster.

## Stop Kafka

```powershell
docker compose down
```
