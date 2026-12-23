from uuid import uuid4
import pytest
from pydantic import ValidationError
from app.domain import MeterReading

def event():
    return {"event_id": str(uuid4()), "meter_id": "METER-0001",
        "station_id": "STATION-01", "measured_at": "2026-12-23T10:00:00+01:00",
        "consumption_kw": 2.4, "voltage_v": 230}

def test_valid_reading_normalizes_to_utc():
    reading = MeterReading.model_validate(event())
    assert reading.measured_at.utcoffset().total_seconds() == 0

def test_negative_consumption_is_rejected():
    data = event()
    data["consumption_kw"] = -1
    with pytest.raises(ValidationError):
        MeterReading.model_validate(data)

def test_naive_timestamp_is_rejected():
    data = event()
    data["measured_at"] = "2026-12-23T10:00:00"
    with pytest.raises(ValidationError):
        MeterReading.model_validate(data)
