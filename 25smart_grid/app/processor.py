import logging
from uuid import uuid4
from app.config import get_settings

log = logging.getLogger(__name__)

class EnergyProcessor:
    def __init__(self, alert_publisher=None):
        self.settings = get_settings()
        self.alert_publisher = alert_publisher

    def process(self, reading):
        if reading.consumption_kw >= self.settings.grid_congestion_threshold_kw:
            alert = {"alert_id": str(uuid4()), "station_id": reading.station_id,
                "observed_load_kw": reading.consumption_kw,
                "threshold_kw": self.settings.grid_congestion_threshold_kw,
                "measured_at": reading.measured_at.isoformat(), "severity": "HIGH"}
            if self.alert_publisher:
                self.alert_publisher(alert)
            log.warning("Potential congestion station=%s load_kw=%.2f",
                reading.station_id, reading.consumption_kw)
