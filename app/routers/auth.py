from fastapi import APIRouter
router = APIRouter(prefix="/api/auth", tags=["Autoryzacja"])

# TODO (Etap 2/3): endpointy zgodnie z docs/endpoints.md
@router.post("/register")
def register():
    pass

@router.post("/login")
def login():
    pass

@router.get("/me")
def me():
    pass