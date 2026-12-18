from .models import Colis
from .schemas import ColisResponse


def to_response(colis: Colis):
    return ColisResponse(
        id=colis.id,
        reference=colis.reference,
        statut=colis.statut,
        date_creation=colis.date_creation,
        client_id=colis.client_id,
        destinataire_id=colis.destinataire_id,
        zone_id=colis.zone_id,
        livreur_id=colis.livreur_id
    )