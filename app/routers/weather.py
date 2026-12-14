from fastapi import APIRouter
from typing import Optional
from datetime import date

router = APIRouter(prefix="/api/weather", tags=["Pogoda"])

# TODO (Etap 2/3): endpointy zgodnie z docs/endpoints.md
@router.get("/current")
def current_weather(location_id: int):
    pass

@router.get("/forecast")
def forecast(location_id: int, days: int):
    pass

@router.get("/compare")
def compare(location_ids: str):
    pass

@router.get("/history")
def weather_history(
    location_id: int,
    date_from: Optional[date] = None,
    date_to: Optional[date] = None,
):
    pass