from fastapi import APIRouter

router = APIRouter(prefix="/api/locations", tags=["Lokalizacje"])

# TODO (Etap 2/3): endpointy zgodnie z docs/endpoints.md
@router.get("/search")
def location_search(q: Optional[str] = None):
    pass

@router.get("/{location_id}")
def delete_favorite(location_id: int):
    pass