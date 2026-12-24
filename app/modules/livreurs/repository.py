from sqlalchemy.orm import Session
from app.modules.livreurs.models import Livreur

class LivreurRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, livreur: Livreur):
        self.db.add(livreur)
        self.db.flush()
        return livreur

    def get_all(self):
        return self.db.query(Livreur).all()

    def get_by_id(self, livreur_id: int):
        return self.db.query(Livreur).filter(Livreur.id == livreur_id).first()

    def update(self, livreur: Livreur):
        self.db.flush()
        return livreur

    def delete(self, livreur: Livreur):
        self.db.delete(livreur)
        self.db.flush()