from datetime import datetime, timedelta, timezone
from sqlalchemy import create_engine, String, Float, DateTime, UniqueConstraint, select, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker
from app.config import get_settings

class Base(DeclarativeBase):
    pass

class ReadingRow(Base):
    __tablename__ = "meter_readings"
    __table_args__ = (UniqueConstraint("event_id", name="uq_meter_readings_event_id"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    event_id: Mapped[str] = mapped_column(String(36), nullable=False)
    meter_id: Mapped[str] = mapped_column(String(64), index=True)
    station_id: Mapped[str] = mapped_column(String(64), index=True)
    measured_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    consumption_kw: Mapped[float] = mapped_column(Float)
    voltage_v: Mapped[float] = mapped_column(Float)

engine = create_engine(get_settings().database_url, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)

def initialize_database():
    Base.metadata.create_all(engine)

def save_reading(reading):
    with SessionLocal.begin() as session:
        exists = session.scalar(select(ReadingRow.id).where(
            ReadingRow.event_id == str(reading.event_id)))
        if exists is not None:
            return False
        session.add(ReadingRow(event_id=str(reading.event_id), meter_id=reading.meter_id,
            station_id=reading.station_id, measured_at=reading.measured_at,
            consumption_kw=reading.consumption_kw, voltage_v=reading.voltage_v))
    return True

def latest_readings(limit=50):
    with SessionLocal() as session:
        rows = session.scalars(select(ReadingRow).order_by(
            ReadingRow.measured_at.desc()).limit(limit)).all()
        return [{"event_id": r.event_id, "meter_id": r.meter_id,
                 "station_id": r.station_id, "measured_at": r.measured_at.isoformat(),
                 "consumption_kw": r.consumption_kw, "voltage_v": r.voltage_v} for r in rows]

def station_loads():
    cutoff = datetime.now(timezone.utc) - timedelta(minutes=5)
    with SessionLocal() as session:
        rows = session.execute(select(ReadingRow.station_id,
            func.sum(ReadingRow.consumption_kw)).where(
            ReadingRow.measured_at >= cutoff).group_by(ReadingRow.station_id)).all()
        return [{"station_id": station, "load_kw": float(load or 0)}
                for station, load in rows]
