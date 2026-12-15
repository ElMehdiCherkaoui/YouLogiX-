from fastapi import FastAPI

from app.core.config import settings
from app.core.exceptions import register_exception_handlers

app = FastAPI(
    title=settings.APP_NAME,
    description="API REST de gestion logistique YouExpress",
    version="1.0.0",
)

register_exception_handlers(app)


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "app": settings.APP_NAME}