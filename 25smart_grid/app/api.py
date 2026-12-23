from fastapi import FastAPI, Query
from fastapi.responses import Response
from sqlalchemy import text
from app.database import initialize_database, latest_readings, station_loads, engine
from app.metrics import metrics_response

app = FastAPI(title="Infiniot Smart Grid Event API", version="1.0.0")

@app.on_event("startup")
def startup():
    initialize_database()

@app.get("/health")
def health():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"status": "healthy", "database": "connected"}
    except Exception:
        return Response('{"status":"unhealthy"}', status_code=503,
                        media_type="application/json")

@app.get("/measurements")
def measurements(limit: int = Query(default=50, ge=1, le=500)):
    return {"items": latest_readings(limit), "limit": limit}

@app.get("/grid/status")
def grid_status():
    return {"stations": station_loads()}

@app.get("/metrics")
def metrics():
    return Response(metrics_response(), media_type="text/plain; version=0.0.4")
