from sqlalchemy.orm import Session
from app.modules.historiques.models import HistoriqueStatut


class HistoriqueRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, historique: HistoriqueStatut):
        self.db.add(historique)
        self.db.flush()
        return historique

    def get_all(self):
        return self.db.query(HistoriqueStatut).all()

    def get_by_id(self, historique_id: int):
        return self.db.query(HistoriqueStatut).filter(
            HistoriqueStatut.id == historique_id
        ).first()

    def get_by_colis_id(self, colis_id: int):
        return self.db.query(HistoriqueStatut).filter(
            HistoriqueStatut.colis_id == colis_id
        ).order_by(HistoriqueStatut.date_changement.asc()).all()
