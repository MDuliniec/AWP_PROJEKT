from fastapi import APIRouter

router = APIRouter(prefix="/api/preferences", tags=["Preferencje"])

# TODO (Etap 2/3): endpointy zgodnie z docs/endpoints.md
@router.get("")
def get_preferences():
    pass

@router.post("")
def post_preferences():
    pass

@router.put("/{activity_id}")
def put_preferences(activity_id: int):
    pass

@router.delete("/{activity_id}")
def delete_preferences(activity_id: int):
    pass
