import argparse, random, time
from datetime import datetime, timezone
from uuid import uuid4
from app.logging_config import configure_logging
from app.producer import EnergyProducer

def make_event(number):
    load = random.uniform(0.2, 12.0)
    if random.random() < 0.03:
        load = random.uniform(860, 1100)
    return {"event_id": str(uuid4()), "meter_id": f"METER-{number:04d}",
        "station_id": f"STATION-{number % 4 + 1:02d}",
        "measured_at": datetime.now(timezone.utc).isoformat(),
        "consumption_kw": round(load, 3), "voltage_v": round(random.uniform(220, 240), 2),
        "source": "smart_meter_simulator"}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--meters", type=int, default=10)
    parser.add_argument("--interval", type=float, default=1.0)
    parser.add_argument("--count", type=int, default=0)
    args = parser.parse_args()
    if args.meters < 1 or args.interval < 0:
        parser.error("--meters must be positive and --interval non-negative")
    configure_logging()
    producer = EnergyProducer()
    sent = 0
    try:
        while args.count == 0 or sent < args.count:
            producer.publish(make_event(sent % args.meters + 1))
            sent += 1
            time.sleep(args.interval)
    except KeyboardInterrupt:
        pass
    finally:
        producer.close()

if __name__ == "__main__":
    main()
