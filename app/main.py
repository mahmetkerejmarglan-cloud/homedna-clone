from fastapi import FastAPI
from app.core.config import settings
from app.api.health import router as health_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="0.1.0"
)

app.include_router(
    health_router,
    prefix=settings.API_V1_STR,
    tags=["Health"]
)
