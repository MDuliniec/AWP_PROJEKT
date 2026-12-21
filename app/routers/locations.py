from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models import Location
from app.schemas import LocationOut, LocationSearchResult
from app.services.open_meteo import search_geocoding

router = APIRouter(prefix="/api/locations", tags=["Lokalizacje"])


@router.get("/search", response_model=list[LocationSearchResult])
def location_search(
    q: Annotated[str, Query(..., min_length=2, max_length=120)],
    db: Annotated[Session, Depends(get_db)],
):
    results = search_geocoding(q.strip())
    saved: list[LocationSearchResult] = []
    for item in results:
        ext_id = item.get("external_id")
        existing = None
        if ext_id is not None:
            existing = db.query(Location).filter(Location.external_id == ext_id).first()
        if existing is None:
            existing = Location(
                name=item["name"],
                country=item.get("country"),
                admin1=item.get("admin1"),
                latitude=item["latitude"],
                longitude=item["longitude"],
                external_id=ext_id,
            )
            db.add(existing)
            db.commit()
            db.refresh(existing)
        saved.append(
            LocationSearchResult(
                name=existing.name,
                country=existing.country,
                admin1=existing.admin1,
                latitude=existing.latitude,
                longitude=existing.longitude,
                external_id=existing.external_id,
            )
        )
    return saved


@router.get("/{location_id}", response_model=LocationOut)
def get_location(location_id: int, db: Annotated[Session, Depends(get_db)]):
    location = db.get(Location, location_id)
    if location is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Nie znaleziono lokalizacji.",
        )
    return location
