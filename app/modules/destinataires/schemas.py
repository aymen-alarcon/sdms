from pydantic import BaseModel, ConfigDict

class DestinatairesCreate(BaseModel):
    id: int
    nom: str
    prenom: str
    telephone: str
    adresse: str

class DestinatairesUpdate(BaseModel):
    id: int
    nom: str
    prenom: str
    telephone: str
    adresse: str

class DestinatairesResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    telephone: str
    adresse: str

model_config = ConfigDict(from_attributes=True)