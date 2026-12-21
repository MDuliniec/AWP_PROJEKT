from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.core.config import settings
from app.db.base import Base
from app.db.seed import seed_activities
from app.db.session import SessionLocal, engine
import app.models  # noqa: F401  (rejestracja modeli w metadanych)
from app.routers import (
    activities, analytics, auth, favorites, health, locations, preferences, reports, weather,
)

BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=BASE_DIR / "templates")


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        seed_activities(db)
    yield


app = FastAPI(
    title=f"{settings.app_name} API",
    description="Analiza pogody i rekomendacje aktywności.",
    version="0.1.0",
    lifespan=lifespan,
)

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

for module in (health, auth, locations, favorites, weather, preferences, reports, analytics, activities):
    app.include_router(module.router)


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def index(request: Request):
    return templates.TemplateResponse(request, "index.html", {"app_name": settings.app_name})
