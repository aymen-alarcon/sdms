from datetime import datetime
from pydantic import BaseModel, ConfigDict
from app.modules.colis.enum import StatutColis


class ColisCreate(BaseModel):
    reference: str
    client_id: int
    destinataire_id: int
    zone_id: int
    livreur_id: int | None = None


class ColisUpdate(BaseModel):
    reference: str | None = None
    destinataire_id: int | None = None
    zone_id: int | None = None
    livreur_id: int | None = None


class ColisResponse(BaseModel):
    id: int
    reference: str
    statut: StatutColis
    date_creation: datetime
    client_id: int
    destinataire_id: int
    zone_id: int
    livreur_id: int | None

    model_config = ConfigDict(from_attributes=True)