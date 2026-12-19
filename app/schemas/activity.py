from pydantic import BaseModel, ConfigDict, Field


class ActivityOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    icon: str | None = None
    description: str | None = None


class ActivityPreferenceBase(BaseModel):
    temp_min: float = Field(..., ge=-60, le=60)
    temp_max: float = Field(..., ge=-60, le=60)
    max_precip_mm: float = Field(..., ge=0, le=500)
    max_wind: float = Field(..., ge=0, le=300)
    max_cloud_pct: float = Field(100, ge=0, le=100)


class ActivityPreferenceCreate(ActivityPreferenceBase):
    activity_id: int = Field(..., gt=0)


class ActivityPreferenceUpdate(ActivityPreferenceBase):
    pass


class ActivityPreferenceOut(ActivityPreferenceBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    activity_id: int
    activity: ActivityOut | None = None
