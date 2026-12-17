from pydantic import BaseModel, ConfigDict

class ZoneCreate(BaseModel):
    nom: str
    code_postal: str

class ZoneUpdate(BaseModel):
    nom: str
    code_postal: str

class ZoneResponse(BaseModel):
    nom: str
    code_postal: str

model_config = ConfigDict(from_attributes=True)