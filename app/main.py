from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.modules.clients.router import router as client_router
from app.modules.zones.router import router as zone_router
from app.modules.livreurs.router import router as livreur_router
from app.modules.destinataires.router import router as destinataire_router
from app.modules.colis.router import router as colis_router
from app.modules.historiques.router import router as historiques_router
from app.modules.utilisateurs.router import router as utilisateur_router

from app.modules.utilisateurs.exceptions import (
    AccessDeniedException,
    InvalidCredentialsException,
    UtilisateurNotFoundException,
    EmailAlreadyExistsException,
    ProfilConflictException,
)

app = FastAPI(title="Smart Delivery Management System")

@app.exception_handler(AccessDeniedException)
async def access_denied_handler(request: Request, exc):
    return JSONResponse(
        status_code=403,
        content={"detail": "Accès interdit."}
    )


@app.exception_handler(InvalidCredentialsException)
async def invalid_credentials_handler(request: Request, exc):
    return JSONResponse(
        status_code=401,
        content={"detail": "Identifiants ou jeton invalides."},
        headers={"WWW-Authenticate": "Bearer"}
    )


@app.exception_handler(UtilisateurNotFoundException)
async def utilisateur_not_found_handler(request: Request, exc):
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)}
    )


@app.exception_handler(EmailAlreadyExistsException)
async def email_conflict_handler(request: Request, exc):
    return JSONResponse(
        status_code=409,
        content={"detail": str(exc)}
    )


@app.exception_handler(ProfilConflictException)
async def profil_conflict_handler(request: Request, exc):
    return JSONResponse(
        status_code=409,
        content={"detail": str(exc)}
    )


app.include_router(client_router)
app.include_router(zone_router)
app.include_router(livreur_router)
app.include_router(destinataire_router)
app.include_router(colis_router)
app.include_router(historiques_router)
app.include_router(utilisateur_router)