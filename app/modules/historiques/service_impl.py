from app.modules.historiques.service import HistoriqueService
from app.modules.historiques.repository import HistoriqueRepository
from app.modules.historiques.models import HistoriqueStatut
from app.modules.historiques.schemas import HistoriqueCreate
from app.modules.historiques.mapper import to_response
from app.modules.historiques.exceptions import (
    HistoriqueNotFoundException,
    ColisNotFoundForHistoriqueException,
    InvalidStatutTransitionException,
)
from app.modules.colis.models import Colis


class HistoriqueServiceImpl(HistoriqueService):

    def __init__(self, repository: HistoriqueRepository):
        self.repository = repository

    def create(self, data: HistoriqueCreate):
        colis = self.repository.db.query(Colis).filter(Colis.id == data.colis_id).first()
        if colis is None:
            raise ColisNotFoundForHistoriqueException(f"Colis with id {data.colis_id} not found")

        if data.ancien_statut is not None and data.ancien_statut == data.nouveau_statut:
            raise InvalidStatutTransitionException(f"New status '{data.nouveau_statut}' must be different from previous status")

        historique = HistoriqueStatut(
            colis_id=data.colis_id,
            ancien_statut=data.ancien_statut,
            nouveau_statut=data.nouveau_statut,
            commentaire=data.commentaire,
        )

        self.repository.create(historique)
        self.repository.db.commit()

        return to_response(historique)

    def get_all(self):
        historiques = self.repository.get_all()
        return [to_response(historique) for historique in historiques]

    def get_by_id(self, historique_id: int):
        historique = self.repository.get_by_id(historique_id)

        if historique is None:
            raise HistoriqueNotFoundException("Historique not found")

        return to_response(historique)

    def get_by_colis_id(self, colis_id: int):
        historiques = self.repository.get_by_colis_id(colis_id)
        return [to_response(historique) for historique in historiques]
