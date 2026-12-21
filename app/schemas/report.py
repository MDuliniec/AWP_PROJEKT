from datetime import date, datetime
from typing import Any
from pydantic import BaseModel, ConfigDict, Field


class ReportCreate(BaseModel):
    location_id: int = Field(..., gt=0)
    date_from: date
    date_to: date


class ReportOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    location_id: int
    date_from: date
    date_to: date
    created_at: datetime
    summary_json: dict[str, Any] | None = None
