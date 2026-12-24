from pydantic import BaseModel, ConfigDict

class ZoneCreate(BaseModel):
    id: int
    nom: str
    code_postal: str

class ZoneUpdate(BaseModel):
    id: int
    nom: str
    code_postal: str

class ZoneResponse(BaseModel):
    id: int
    nom: str
    code_postal: str

model_config = ConfigDict(from_attributes=True)