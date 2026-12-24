from fastapi import FastAPI

from app.modules.clients.router import router as client_router
from app.modules.zones.router import router as zone_router
from app.modules.livreurs.router import router as livreur_router
from app.modules.destinataires.router import router as destinataire_router
from app.modules.colis.router import router as colis_router
from app.modules.historiques.router import router as historiques_router
from app.modules.utilisateurs.router import router as utilisateur_router

app = FastAPI(title="Smart Delivery Management System")

app.include_router(client_router)
app.include_router(zone_router)
app.include_router(livreur_router)
app.include_router(destinataire_router)
app.include_router(colis_router)
app.include_router(historiques_router)
app.include_router(utilisateur_router)