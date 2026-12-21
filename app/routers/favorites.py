from fastapi import APIRouter
from typing import Optional

router = APIRouter(prefix="/api/favorites", tags=["Ulubione"])

# TODO (Etap 2/3): endpointy zgodnie z docs/endpoints.md
@router.get("")
def list_favorites(q: Optional[str] = None):
    pass

@router.post("", status_code=201)
def add_favorite():
    pass

@router.delete("/{favorite_id}", status_code=204)
def delete_favorite(favorite_id: int):
    pass