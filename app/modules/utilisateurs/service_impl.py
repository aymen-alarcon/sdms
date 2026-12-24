import os
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from sqlalchemy.exc import IntegrityError

from app.modules.utilisateurs.exceptions import (
    EmailAlreadyExistsException,
    InvalidCredentialsException,
    ProfilConflictException,
    UtilisateurNotFoundException,
)
from app.modules.utilisateurs.mapper import to_model, to_response
from app.modules.utilisateurs.repository import UtilisateurRepository
from app.modules.utilisateurs.schemas import (
    UtilisateurCreate, UtilisateurLogin,
    UtilisateurResponse, TokenResponse, UtilisateurUpdate
)
from app.modules.utilisateurs.service import UtilisateurService

def get_secret_key() -> str:
    secret = os.environ.get("JWT_SECRET_KEY", "")
    if len(secret.encode("utf-8")) < 32:
        raise RuntimeError("Configurez JWT_SECRET_KEY avec une clé aléatoire d'au moins 32 octets.")
    return secret


class UtilisateurServiceImpl(UtilisateurService):
    def __init__(self, repository: UtilisateurRepository):
        self.repository = repository

    def create(self, data: UtilisateurCreate):
        email = str(data.email).strip().lower()

        if self.repository.get_by_email(email):
            raise EmailAlreadyExistsException("Cet email est déjà utilisé.")

        password = data.password.get_secret_value()
        password_hash = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt(rounds=12),
        ).decode("utf-8")

        utilisateur = to_model(data, password_hash)

        try:
            saved = self.repository.create(utilisateur)
            self.repository.db.commit()
        except IntegrityError:
            raise ProfilConflictException("Compte incompatible avec les contraintes de la base : ")
        return to_response(saved)

    def get_by_id(self, id: int):
        utilisateur = self.repository.get_by_id(id)
        if utilisateur is None:
            raise UtilisateurNotFoundException("Utilisateur introuvable.")
        return to_response(utilisateur)

    def get_all(self) -> list[UtilisateurResponse]:
        return [
            to_response(utilisateur)
            for utilisateur in self.repository.get_all()
        ]

    def login(self, data: UtilisateurLogin):
        email = data.email.strip().lower()
        utilisateur = self.repository.get_by_email(email)

        password = data.password.get_secret_value().encode("utf-8")
        if not password or len(password) > 72 or b"\x00" in password:
            raise InvalidCredentialsException("Identifiants ou jeton invalides.")

        stored_hash = (
            utilisateur.password_hash.encode("utf-8")
            if utilisateur is not None else bcrypt.hashpw(b"dummy-not-a-real-account", bcrypt.gensalt(rounds=12))
        )

        try:
            password_valid = bcrypt.checkpw(password, stored_hash)
        except ValueError:
            raise InvalidCredentialsException("Identifiants ou jeton invalides.") from None

        if utilisateur is None or not password_valid:
            raise InvalidCredentialsException("Identifiants ou jeton invalides.")

        now = datetime.now(timezone.utc)
        payload = {
            "sub": str(utilisateur.id),
            "iat": now,
            "exp": now + timedelta(minutes=30),
            "iss": "smart-delivery",
            "aud": "smart-delivery-api",
        }

        token = jwt.encode(payload, get_secret_key(), algorithm="HS256")
        return TokenResponse(access_token=token)

    def get_current_user(self, token: str) -> UtilisateurResponse:
        secret = get_secret_key()
        try:
            payload = jwt.decode(
                token,
                secret,
                algorithms=["HS256"],
                issuer="smart-delivery",
                audience="smart-delivery-api",
                options={"require": ["sub", "iat", "exp", "iss", "aud"]},
            )
            utilisateur_id = int(payload["sub"])
        except (jwt.InvalidTokenError, ValueError, TypeError, KeyError):
            raise InvalidCredentialsException("Identifiants ou jeton invalides.") from None

        if not 0 < utilisateur_id <= 2147483647:
            raise InvalidCredentialsException("Identifiants ou jeton invalides.")

        utilisateur = self.repository.get_by_id(utilisateur_id)
        if utilisateur is None:
            raise InvalidCredentialsException("Identifiants ou jeton invalides.")

        return to_response(utilisateur)

    def update(self, id: int, data: UtilisateurUpdate):
        utilisateur = self.repository.get_by_id(id)

        if utilisateur is None:
            raise UtilisateurNotFoundException(
                "Utilisateur introuvable."
            )

        email = str(data.email).strip().lower()

        existing = self.repository.get_by_email(email)

        if existing is not None and existing.id != id:
            raise EmailAlreadyExistsException(
                "Cet email est déjà utilisé."
            )

        password = data.password.get_secret_value().encode("utf-8")

        utilisateur.password_hash = bcrypt.hashpw(
            password,
            bcrypt.gensalt(rounds=12)
        ).decode("utf-8")

        utilisateur.email = email
        utilisateur.role = data.role

        if "livreur_id" in data.model_fields_set:
            utilisateur.livreur_id = data.livreur_id

        if "client_id" in data.model_fields_set:
            utilisateur.client_id = data.client_id

        try:
            saved = self.repository.update(utilisateur)

        except IntegrityError:
            self.repository.db.rollback()

            raise ProfilConflictException("Compte incompatible avec les contraintes de la base.")

        return to_response(saved)