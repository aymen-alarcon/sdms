from pydantic import BaseModel, ConfigDict


class ClientCreate(BaseModel):
    nom: str
    prenom: str
    email: str
    telephone: str
    adresse: str


class ClientUpdate(BaseModel):
    nom: str
    prenom: str
    email: str
    telephone: str
    adresse: str


class ClientResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    email: str
    telephone: str
    adresse: str

    model_config = ConfigDict(from_attributes=True)