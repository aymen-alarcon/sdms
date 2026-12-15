import logging

from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.core.exceptions import SDMSException


async def sdms_exception_handler(request: Request, exc: SDMSException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status": exc.status_code,
            "message": exc.message
        }
    )


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "status": 422,
            "message": "Données invalides"
        }
    )


async def unexpected_exception_handler(request: Request, exc: Exception):
    logging.error(str(exc), exc_info=exc)

    return JSONResponse(
        status_code=500,
        content={
            "status": 500,
            "message": "Erreur interne du serveur"
        }
    )