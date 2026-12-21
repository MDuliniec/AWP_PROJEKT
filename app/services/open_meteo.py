from datetime import date
from typing import Any

import httpx
from fastapi import HTTPException, status

from app.core.config import settings


def search_geocoding(query: str, count: int = 10, language: str = "pl") -> list[dict[str, Any]]:
    try:
        with httpx.Client(timeout=10.0) as client:
            resp = client.get(
                settings.open_meteo_geocoding_url,
                params={"name": query, "count": count, "language": language, "format": "json"},
            )
            resp.raise_for_status()
            data = resp.json()
    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Błąd komunikacji z zewnętrznym API geokodowania: {exc}",
        ) from exc

    results = data.get("results") or []
    return [
        {
            "name": item.get("name", query),
            "country": item.get("country"),
            "admin1": item.get("admin1"),
            "latitude": item.get("latitude"),
            "longitude": item.get("longitude"),
            "external_id": item.get("id"),
        }
        for item in results
        if item.get("latitude") is not None and item.get("longitude") is not None
    ]


def fetch_forecast(latitude: float, longitude: float, days: int = 7) -> dict[str, Any]:
    try:
        with httpx.Client(timeout=12.0) as client:
            resp = client.get(
                settings.open_meteo_forecast_url,
                params={
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": "temperature_2m,precipitation,wind_speed_10m,cloud_cover,weather_code",
                    "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max,weather_code",
                    "forecast_days": days,
                    "timezone": "auto",
                },
            )
            resp.raise_for_status()
            return resp.json()
    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Błąd pobierania prognozy z zewnętrznego API: {exc}",
        ) from exc


def fetch_archive(latitude: float, longitude: float, date_from: date, date_to: date) -> dict[str, Any]:
    try:
        with httpx.Client(timeout=12.0) as client:
            resp = client.get(
                settings.open_meteo_archive_url,
                params={
                    "latitude": latitude,
                    "longitude": longitude,
                    "start_date": date_from.isoformat(),
                    "end_date": date_to.isoformat(),
                    "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max,weather_code",
                    "timezone": "auto",
                },
            )
            resp.raise_for_status()
            return resp.json()
    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Błąd pobierania danych archiwalnych z zewnętrznego API: {exc}",
        ) from exc
