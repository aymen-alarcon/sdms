from app.modules.utilisateurs.models import Utilisateur
from app.modules.utilisateurs.schemas import (
    UtilisateurCreate, UtilisateurResponse,
)


def to_model(data: UtilisateurCreate, password_hash: str) -> Utilisateur:
    return Utilisateur(
        email=str(data.email).strip().lower(),
        password_hash=password_hash,
        role=data.role,
        livreur_id=data.livreur_id,
        client_id=data.client_id,
    )


def to_response(utilisateur: Utilisateur) -> UtilisateurResponse:
    return UtilisateurResponse.model_validate(utilisateur)

def apply_update(utilisateur: Utilisateur, changes: dict):
    allowed_fields = (
        "email",
        "role",
        "livreur_id",
        "client_id",
        "password_hash"
    )

    for field in allowed_fields:

        if field in changes:
            setattr(utilisateur, field, changes[field])

    return utilisateur