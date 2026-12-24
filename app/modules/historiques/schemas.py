from datetime import datetime
from pydantic import BaseModel, ConfigDict
from app.modules.colis.enum import StatutColis


class HistoriqueCreate(BaseModel):
    colis_id: int
    ancien_statut: StatutColis | None = None
    nouveau_statut: StatutColis
    commentaire: str | None = None


class HistoriqueResponse(BaseModel):
    id: int
    colis_id: int
    ancien_statut: StatutColis | None = None
    nouveau_statut: StatutColis
    commentaire: str | None = None
    date_changement: datetime

    model_config = ConfigDict(from_attributes=True)
