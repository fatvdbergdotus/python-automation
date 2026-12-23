from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    kafka_bootstrap_servers: str = "localhost:9092"
    database_url: str = "postgresql+psycopg://grid:gridpass@localhost:5432/grid"
    kafka_topic: str = "energy.measurements"
    kafka_dlq_topic: str = "energy.measurements.dlq"
    kafka_alert_topic: str = "energy.alerts"
    kafka_group_id: str = "grid-processors"
    grid_congestion_threshold_kw: float = 850.0
    log_level: str = "INFO"

@lru_cache
def get_settings():
    return Settings()
