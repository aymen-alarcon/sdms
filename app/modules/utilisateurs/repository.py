from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.modules.utilisateurs.models import Utilisateur


class UtilisateurRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, id: int):
        return self.db.query(Utilisateur).filter(Utilisateur.id == id).first()

    def get_by_email(self, email: str):
        return self.db.query(Utilisateur).filter(Utilisateur.email == email).first()

    def get_all(self) -> list[Utilisateur]:
        return self.db.query(Utilisateur).all()

    def create(self, utilisateur: Utilisateur):
        self.db.add(utilisateur)
        self.db.flush()
        return utilisateur

    def update(self, utilisateur: Utilisateur):
        self.db.flush()
        self.db.refresh(utilisateur)
        self.db.commit()
        return utilisateur