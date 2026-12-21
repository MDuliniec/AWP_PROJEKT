from fastapi import APIRouter

router = APIRouter(prefix="/api/dashboard", tags=["Dashboard"])

# TODO (Etap 5): endpoint zgodnie z docs/endpoints.md
@router.get("/summary")
def dashboard_summary():
    pass