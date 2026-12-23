from datetime import datetime, timezone
from uuid import uuid4
from app.domain import MeterReading
from app.processor import EnergyProcessor

def reading(load):
    return MeterReading(event_id=uuid4(), meter_id="METER-0001",
        station_id="STATION-01", measured_at=datetime.now(timezone.utc),
        consumption_kw=load, voltage_v=230)

def test_high_load_publishes_alert():
    alerts = []
    EnergyProcessor(alerts.append).process(reading(900))
    assert len(alerts) == 1
    assert alerts[0]["severity"] == "HIGH"

def test_normal_load_does_not_publish_alert():
    alerts = []
    EnergyProcessor(alerts.append).process(reading(4))
    assert alerts == []
