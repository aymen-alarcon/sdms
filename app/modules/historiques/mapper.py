from app.modules.historiques.models import HistoriqueStatut
from app.modules.historiques.schemas import HistoriqueResponse


def to_response(historique: HistoriqueStatut) -> HistoriqueResponse:
    return HistoriqueResponse(
        id=historique.id,
        colis_id=historique.colis_id,
        ancien_statut=historique.ancien_statut,
        nouveau_statut=historique.nouveau_statut,
        commentaire=historique.commentaire,
        date_changement=historique.date_changement,
    )
