from app.schemas.activity import ActivityOut, ActivityPreferenceCreate, ActivityPreferenceOut, ActivityPreferenceUpdate
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse, UserOut
from app.schemas.location import FavoriteCreate, FavoriteOut, LocationCreate, LocationOut, LocationSearchResult
from app.schemas.report import ReportCreate, ReportOut
from app.schemas.weather import WeatherCompareOut, WeatherSnapshotOut

__all__ = [
    "ActivityOut",
    "ActivityPreferenceCreate",
    "ActivityPreferenceOut",
    "ActivityPreferenceUpdate",
    "LoginRequest",
    "RegisterRequest",
    "TokenResponse",
    "UserOut",
    "FavoriteCreate",
    "FavoriteOut",
    "LocationCreate",
    "LocationOut",
    "LocationSearchResult",
    "ReportCreate",
    "ReportOut",
    "WeatherCompareOut",
    "WeatherSnapshotOut",
]
