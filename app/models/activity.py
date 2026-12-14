from sqlalchemy import Float, ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Activity(Base):
    __tablename__ = "activities"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True)
    icon: Mapped[str | None] = mapped_column(String(50))  # nazwa ikony Bootstrap Icons
    description: Mapped[str | None] = mapped_column(String(500))


class ActivityPreference(Base):
    """Preferowane warunki pogodowe użytkownika dla danej aktywności."""

    __tablename__ = "activity_preferences"
    __table_args__ = (UniqueConstraint("user_id", "activity_id"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    activity_id: Mapped[int] = mapped_column(ForeignKey("activities.id", ondelete="CASCADE"))
    temp_min: Mapped[float] = mapped_column(Float)
    temp_max: Mapped[float] = mapped_column(Float)
    max_precip_mm: Mapped[float] = mapped_column(Float)
    max_wind: Mapped[float] = mapped_column(Float)
    max_cloud_pct: Mapped[float] = mapped_column(Float, default=100)

    user = relationship("User", back_populates="preferences")
    activity = relationship("Activity")
