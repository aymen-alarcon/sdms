from pydantic import BaseModel, ConfigDict

class DestinatairesCreate(BaseModel):
    nom: str
    prenom: str
    telephone: int
    adress: str

class DestinatairesUpdate(BaseModel):
    nom: str
    prenom: str
    telephone: int
    adress: str

class DestinatairesResponse(BaseModel):
    nom: str
    prenom: str
    telephone: int
    adress: str

model_config = ConfigDict(from_attributes=True)