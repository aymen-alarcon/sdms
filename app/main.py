from fastapi import FastAPI

from app.modules.clients.router import router as client_router
from app.modules.zones.router import router as zone_router
from app.modules.livreurs.router import router as livreur_router
from app.modules.destinataires.router import router as destinataire_router


app = FastAPI(title="Smart Delivery Management System")

app.include_router(client_router)
app.include_router(zone_router)
app.include_router(livreur_router)
app.include_router(destinataire_router)