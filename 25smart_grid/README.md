# Infiniot Smart Grid Kafka Demo

A practical Python event-streaming project for an energy technology interview.

## Features
- Smart-meter telemetry simulator
- Kafka producer with `acks=all`, idempotence, retries, compression and meter-key partitioning
- Consumer group, manual offset commits and at-least-once processing
- Pydantic event validation and dead-letter topic
- PostgreSQL persistence with unique event IDs for duplicate protection
- Congestion alert topic
- FastAPI read API, health endpoint and Prometheus metrics
- Docker Compose, structured logs and pytest tests

## Run
Requirements: Docker Desktop, Python 3.12+.

```bash
cp .env.example .env
docker compose up -d
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Terminal 1:
```bash
python -m app.consumer
```
Terminal 2:
```bash
uvicorn app.api:app --reload
```
Terminal 3:
```bash
python -m app.simulator --meters 12 --interval 0.5 --count 100
```

API: http://localhost:8000/docs
Health: http://localhost:8000/health
Measurements: http://localhost:8000/measurements
Grid status: http://localhost:8000/grid/status
Metrics: http://localhost:8000/metrics

## Kafka inspection
```bash
docker compose exec kafka kafka-topics --bootstrap-server localhost:29092 --list
docker compose exec kafka kafka-consumer-groups --bootstrap-server localhost:29092 --describe --group grid-processors
```

## Key design decisions
- `meter_id` is the Kafka key. Events for a meter are routed to the same partition, preserving per-meter ordering within that partition.
- Auto-commit is disabled. The consumer commits only after validation, processing and database persistence.
- Kafka can redeliver after a crash between database commit and Kafka offset commit. A unique `event_id` in PostgreSQL makes persistence idempotent.
- Invalid events are published to a DLQ before the source offset is committed.
- This is at-least-once processing, not end-to-end exactly-once processing.

## Production discussion points
Schema Registry with Avro/Protobuf, TLS/SASL and ACLs, retry topics with delay, transactional outbox, Kubernetes, autoscaling, consumer-lag alerting, tracing, load testing and chaos testing.

A useful interview demo: start two consumer instances with the same group ID and observe partition assignment/rebalancing. Then inject malformed JSON and inspect the DLQ.
