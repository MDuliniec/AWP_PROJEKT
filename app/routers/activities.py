from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models import Activity
from app.schemas import ActivityOut

router = APIRouter(prefix="/api/activities", tags=["Aktywności"])


@router.get("", response_model=list[ActivityOut])
def get_activities(db: Annotated[Session, Depends(get_db)]):
    return db.query(Activity).order_by(Activity.name.asc()).all()
