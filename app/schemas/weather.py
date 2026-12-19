from datetime import date, datetime
from pydantic import BaseModel, ConfigDict


class WeatherSnapshotOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    location_id: int
    fetched_at: datetime
    forecast_date: date
    temp_min: float | None = None
    temp_max: float | None = None
    temp_avg: float | None = None
    precipitation_mm: float | None = None
    wind_speed_max: float | None = None
    cloud_cover_pct: float | None = None
    weather_code: int | None = None
    kind: str


class WeatherCompareItem(BaseModel):
    location_id: int
    location_name: str
    country: str | None = None
    snapshot: WeatherSnapshotOut | None = None


class WeatherCompareOut(BaseModel):
    items: list[WeatherCompareItem]
