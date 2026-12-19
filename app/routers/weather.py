from datetime import date
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models import Location, WeatherSnapshot
from app.schemas import WeatherSnapshotOut
from app.schemas.weather import WeatherCompareItem, WeatherCompareOut
from app.services.open_meteo import fetch_forecast

router = APIRouter(prefix="/api/weather", tags=["Pogoda"])


def _upsert_snapshot(
    db: Session,
    location_id: int,
    forecast_date: date,
    kind: str,
    temp_min: float | None,
    temp_max: float | None,
    temp_avg: float | None,
    precipitation_mm: float | None,
    wind_speed_max: float | None,
    cloud_cover_pct: float | None,
    weather_code: int | None,
) -> WeatherSnapshot:
    snap = (
        db.query(WeatherSnapshot)
        .filter(
            WeatherSnapshot.location_id == location_id,
            WeatherSnapshot.forecast_date == forecast_date,
            WeatherSnapshot.kind == kind,
        )
        .first()
    )
    if snap is None:
        snap = WeatherSnapshot(
            location_id=location_id,
            forecast_date=forecast_date,
            kind=kind,
        )
        db.add(snap)

    snap.temp_min = temp_min
    snap.temp_max = temp_max
    snap.temp_avg = temp_avg
    snap.precipitation_mm = precipitation_mm
    snap.wind_speed_max = wind_speed_max
    snap.cloud_cover_pct = cloud_cover_pct
    snap.weather_code = weather_code
    return snap


@router.get("/current", response_model=WeatherSnapshotOut)
def current_weather(
    location_id: Annotated[int, Query(..., gt=0)],
    db: Annotated[Session, Depends(get_db)],
):
    location = db.get(Location, location_id)
    if location is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lokalizacja nie istnieje.")

    data = fetch_forecast(location.latitude, location.longitude, days=1)
    current = data.get("current") or {}
    today = date.today()
    temp = current.get("temperature_2m")

    snap = _upsert_snapshot(
        db=db,
        location_id=location.id,
        forecast_date=today,
        kind="current",
        temp_min=temp,
        temp_max=temp,
        temp_avg=temp,
        precipitation_mm=current.get("precipitation"),
        wind_speed_max=current.get("wind_speed_10m"),
        cloud_cover_pct=current.get("cloud_cover"),
        weather_code=current.get("weather_code"),
    )
    db.commit()
    db.refresh(snap)
    return snap


@router.get("/forecast", response_model=list[WeatherSnapshotOut])
def forecast(
    location_id: Annotated[int, Query(..., gt=0)],
    db: Annotated[Session, Depends(get_db)],
    days: Annotated[int, Query(ge=1, le=16)] = 7,
):
    location = db.get(Location, location_id)
    if location is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lokalizacja nie istnieje.")

    data = fetch_forecast(location.latitude, location.longitude, days=days)
    daily = data.get("daily") or {}
    dates = daily.get("time") or []
    t_max = daily.get("temperature_2m_max") or []
    t_min = daily.get("temperature_2m_min") or []
    precip = daily.get("precipitation_sum") or []
    wind = daily.get("wind_speed_10m_max") or []
    codes = daily.get("weather_code") or []

    snapshots: list[WeatherSnapshot] = []
    for i, d_str in enumerate(dates):
        f_date = date.fromisoformat(d_str)
        hi = t_max[i] if i < len(t_max) else None
        lo = t_min[i] if i < len(t_min) else None
        avg = ((hi + lo) / 2.0) if (hi is not None and lo is not None) else (hi if hi is not None else lo)
        snap = _upsert_snapshot(
            db=db,
            location_id=location.id,
            forecast_date=f_date,
            kind="forecast",
            temp_min=lo,
            temp_max=hi,
            temp_avg=avg,
            precipitation_mm=precip[i] if i < len(precip) else None,
            wind_speed_max=wind[i] if i < len(wind) else None,
            cloud_cover_pct=None,
            weather_code=codes[i] if i < len(codes) else None,
        )
        snapshots.append(snap)

    db.commit()
    for s in snapshots:
        db.refresh(s)
    return snapshots


@router.get("/compare", response_model=WeatherCompareOut)
def compare(
    location_ids: Annotated[str, Query(..., description="Lista ID oddzielona przecinkami, np. 1,2,3")],
    db: Annotated[Session, Depends(get_db)],
):
    try:
        ids = [int(part.strip()) for part in location_ids.split(",") if part.strip()]
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Parametr location_ids musi zawierać liczby całkowite oddzielone przecinkami.",
        ) from exc

    if not ids:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Podaj co najmniej jedno location_id.")

    items: list[WeatherCompareItem] = []
    for loc_id in ids:
        loc = db.get(Location, loc_id)
        if loc is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Lokalizacja o ID {loc_id} nie istnieje.",
            )
        snap = (
            db.query(WeatherSnapshot)
            .filter(WeatherSnapshot.location_id == loc.id)
            .order_by(WeatherSnapshot.fetched_at.desc())
            .first()
        )
        items.append(
            WeatherCompareItem(
                location_id=loc.id,
                location_name=loc.name,
                country=loc.country,
                snapshot=WeatherSnapshotOut.model_validate(snap) if snap else None,
            )
        )
    return WeatherCompareOut(items=items)


@router.get("/history", response_model=list[WeatherSnapshotOut])
def weather_history(
    location_id: Annotated[int, Query(..., gt=0)],
    db: Annotated[Session, Depends(get_db)],
    date_from: date | None = None,
    date_to: date | None = None,
):
    loc = db.get(Location, location_id)
    if loc is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lokalizacja nie istnieje.")

    query = db.query(WeatherSnapshot).filter(WeatherSnapshot.location_id == location_id)
    if date_from is not None:
        query = query.filter(WeatherSnapshot.forecast_date >= date_from)
    if date_to is not None:
        query = query.filter(WeatherSnapshot.forecast_date <= date_to)
    return query.order_by(WeatherSnapshot.forecast_date.desc()).all()
