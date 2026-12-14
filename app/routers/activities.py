from fastapi import APIRouter

router = APIRouter(prefix="/api/activities", tags=["Aktywności"])

@router.get("")
def get_activities():
    pass
