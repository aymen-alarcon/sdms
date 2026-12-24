from datetime import datetime

from pydantic import (BaseModel, ConfigDict, EmailStr, Field, SecretStr)

from app.modules.utilisateurs.models import RoleUtilisateur

class UtilisateurCreate(BaseModel):
    email: EmailStr = Field(max_length=255)
    password: SecretStr
    role: RoleUtilisateur
    livreur_id: int | None = None
    client_id: int | None = None

class UtilisateurLogin(BaseModel):
    email: str
    password: SecretStr

class UtilisateurResponse(BaseModel):
    id: int
    email: EmailStr
    role: RoleUtilisateur
    date_creation: datetime
    livreur_id: int | None = None
    client_id: int | None = None

    model_config = ConfigDict(from_attributes=True)

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UtilisateurUpdate(BaseModel):
    email: EmailStr
    password: SecretStr
    role: RoleUtilisateur
    livreur_id: int | None = None
    client_id: int | None = None

    model_config = ConfigDict(extra="forbid")

class UtilisateurLogin(BaseModel):
    email: EmailStr
    password: SecretStr