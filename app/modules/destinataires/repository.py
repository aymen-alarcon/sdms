from sqlalchemy.orm import Session
from app.modules.destinataires.models import Destinataire

class DestinataireRepository:
    def __init__(self, db=Session):
        self.db = db

    def create(self, destinataire: Destinataire):
        self.db.add(destinataire)
        self.db.flush()
        return destinataire

    def get_all(self):
        return self.db.query(Destinataire).all()

    def get_by_id(self, destinataire_id: int):
        return self.db.query(Destinataire).filter(Destinataire.id == destinataire_id).first()

    def update(self, destinataire: Destinataire):
        self.db.flush()
        return destinataire

    def delete(self, destinataire: Destinataire):
        self.db.delete(destinataire)
        self.db.flush()