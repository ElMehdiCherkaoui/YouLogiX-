from fastapi import FastAPI

from app.core.config import settings
from app.core.exceptions import register_exception_handlers
from app.modules.auth.router import router as auth_router
from app.modules.chatbot.router import router as chatbot_router
from app.modules.clients.router import router as clients_router
from app.modules.colis.router import router as colis_router
from app.modules.destinataires.router import router as destinataires_router
from app.modules.livreurs.router import router as livreurs_router
from app.modules.zones.router import router as zones_router

app = FastAPI(title=settings.APP_NAME)

register_exception_handlers(app)

app.include_router(auth_router, prefix="/api/v1")
app.include_router(zones_router, prefix="/api/v1")
app.include_router(clients_router, prefix="/api/v1")
app.include_router(destinataires_router, prefix="/api/v1")
app.include_router(livreurs_router, prefix="/api/v1")
app.include_router(colis_router, prefix="/api/v1")
app.include_router(chatbot_router, prefix="/api/v1")


@app.get("/", tags=["Health"])
def health_check():
    return {"status": "ok", "app": settings.APP_NAME}