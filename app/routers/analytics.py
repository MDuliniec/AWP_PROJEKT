from fastapi import APIRouter
from datetime import date
router = APIRouter(prefix="/api/analytics", tags=["Analityka i rekomendacje"])

# TODO (Etap 2/3): endpointy zgodnie z docs/endpoints.md
@router.get("/recommendations")
def recommendations(location_id: int, date: date):
    pass

@router.get("/analytics/forecast")
def analytics_forecast(location_id: int, parameter: str, days: int):
    pass