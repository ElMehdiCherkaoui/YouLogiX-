from fastapi import FastAPI

from app.core.config import settings
from app.core.exceptions import register_exception_handlers
from app.modules.zones.router import router as zones_router

app = FastAPI(title=settings.APP_NAME)

register_exception_handlers(app)
app.include_router(zones_router, prefix="/api/v1")


@app.get("/")
def health_check():
    return {"status": "ok", "app": settings.APP_NAME}