from datetime import datetime, timezone
from uuid import UUID
from pydantic import BaseModel, Field, field_validator

class MeterReading(BaseModel):
    event_id: UUID
    meter_id: str = Field(min_length=3, max_length=64)
    station_id: str = Field(min_length=2, max_length=64)
    measured_at: datetime
    consumption_kw: float = Field(ge=0, le=100000)
    voltage_v: float = Field(gt=0, le=1000)
    source: str = "smart_meter"

    @field_validator("measured_at")
    @classmethod
    def aware_timestamp(cls, value):
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("measured_at must include a timezone")
        return value.astimezone(timezone.utc)
