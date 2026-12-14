from datetime import date, datetime

from sqlalchemy import Date, DateTime, Float, ForeignKey, Integer, String, UniqueConstraint, func 
from sqlalchemy.orm import Mapped, mapped_column, relationship


from app.db.base import Base


class WeatherSnapshot(Base):
    """Historia pobranych danych pogodowych (current / forecast / historical)."""

    __tablename__ = "weather_snapshots"
    __table_args__ = (UniqueConstraint("location_id", "forecast_date", "kind"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    location_id: Mapped[int] = mapped_column(ForeignKey("locations.id", ondelete="CASCADE"), index=True)
    fetched_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    forecast_date: Mapped[date] = mapped_column(Date, index=True)
    temp_min: Mapped[float | None] = mapped_column(Float)
    temp_max: Mapped[float | None] = mapped_column(Float)
    temp_avg: Mapped[float | None] = mapped_column(Float)
    precipitation_mm: Mapped[float | None] = mapped_column(Float)
    wind_speed_max: Mapped[float | None] = mapped_column(Float)
    cloud_cover_pct: Mapped[float | None] = mapped_column(Float)
    weather_code: Mapped[int | None] = mapped_column(Integer)
    kind: Mapped[str] = mapped_column(String(20), default="forecast")  # current | forecast | historical

    location = relationship("Location", back_populates="snapshots")
