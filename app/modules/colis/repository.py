from sqlalchemy.orm import Session
from app.modules.colis.models import Colis


class ColisRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, colis: Colis):
        self.db.add(colis)
        self.db.flush()
        return colis

    def get_all(self):
        return self.db.query(Colis).all()

    def get_by_id(self, colis_id: int):
        return self.db.query(Colis).filter(
            Colis.id == colis_id
        ).first()

    def get_by_livreur_id(self, livreur_id: int):
        return self.db.query(Colis).filter(
            Colis.livreur_id == livreur_id
        ).all()

    def get_by_client_id(self, client_id: int):
        return self.db.query(Colis).filter(
            Colis.client_id == client_id
        ).all()

    def get_by_zone_id(self, zone_id: int):
        return self.db.query(Colis).filter(
            Colis.zone_id == zone_id
        ).all()

    def update(self, colis: Colis):
        self.db.flush()
        return colis

    def delete(self, colis: Colis):
        self.db.delete(colis)
        self.db.flush()