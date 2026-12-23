# Simple Python Kafka Example

A minimal Kafka producer/consumer example using Python and `confluent-kafka`.

## Requirements

- Docker Desktop
- Python 3.10 or newer

## 1. Start Kafka

Open PowerShell in this project folder:

```powershell
docker compose up -d
docker compose ps
```

## 2. Create a Python environment

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks activation:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 3. Run the consumer

Open terminal 1:

```powershell
python consumer.py
```

## 4. Run the producer

Open terminal 2:

```powershell
python producer.py
```

The producer sends ten JSON messages to the `temperature` topic. The consumer prints them.

## 5. Stop Kafka

```powershell
docker compose down
```

## Concepts shown

- Producer and consumer
- Kafka topic (`temperature`)
- Message key (`sensor_01`)
- JSON serialization
- Consumer group (`temperature-consumers`)
- Delivery callback and producer flush
- Independent producer and consumer processes

## Note about offsets

The consumer uses the `earliest` reset policy. This applies when the consumer group has no committed offset yet. To replay from the beginning, use a new `group.id` or reset the group's offsets while the consumer is stopped.
