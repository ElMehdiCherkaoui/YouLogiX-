from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.core.logging import logger


class AppException(Exception):
    def __init__(self, message: str, status_code: int = 400) -> None:
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class NotFoundException(AppException):
    def __init__(self, message: str) -> None:
        super().__init__(message=message, status_code=404)


class BusinessRuleException(AppException):
    def __init__(self, message: str) -> None:
        super().__init__(message=message, status_code=400)


class ExternalServiceException(AppException):
    def __init__(self, message: str) -> None:
        super().__init__(message=message, status_code=502)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(AppException)
    async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
        logger.warning(f"{request.method} {request.url.path} -> {exc.message}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.message},
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        logger.error(f"Unexpected error on {request.url.path}: {exc}")
        return JSONResponse(
            status_code=500,
            content={"detail": "Erreur interne du serveur."},
        )