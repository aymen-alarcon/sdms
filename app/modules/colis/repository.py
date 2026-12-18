from sqlalchemy.orm import Session
from app.modules.colis.models import Colis

class ColisRepository():
    def __init__(self, db: Session):
        self.db = db

    def create(self, colis: Colis):
        self.db.create(colis)
        self.db.flush()

    def update(self, colis: Colis):
        self.db.flush(colis)

    def get_by_id(self, id: int):
        return self.db.query(Colis).filter(Colis.id == id)

    def get_by_livreur_id(self, id: int):
        return self.db.query(Colis).filter(Colis.livreur_id == id)

    def get_by_client_id(self, id: int):
        return self.db.query(Colis).filter(Colis.livreur_id == id)

    def get_all(self):
        return self.db.query(Colis).all()

    def delete(self, colis: Colis):
        self.db.delete(colis)
        self.db.flush()