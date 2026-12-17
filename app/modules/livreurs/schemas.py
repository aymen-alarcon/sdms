from pydantic import BaseModel, ConfigDict

class LivreurCreate(BaseModel):
    nom: str
    code_postal: str

class LivreurUpdate(BaseModel):
    nom: str
    code_postal: str

class LivreurResponse(BaseModel):
    nom: str
    code_postal: str

model_config = ConfigDict(from_attributes=True)