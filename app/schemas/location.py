from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field


class LocationSearchResult(BaseModel):
    name: str
    country: str | None = None
    admin1: str | None = None
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    external_id: int | None = None


class LocationCreate(LocationSearchResult):
    pass


class LocationOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    country: str | None = None
    admin1: str | None = None
    latitude: float
    longitude: float
    external_id: int | None = None


class FavoriteCreate(BaseModel):
    location_id: int = Field(..., gt=0)


class FavoriteOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    location_id: int
    added_at: datetime
    location: LocationOut
