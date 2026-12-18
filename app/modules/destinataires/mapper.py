from app.modules.destinataires.models import Destinataire
from app.modules.destinataires.schemas import DestinatairesResponse

def to_response(destinataire: Destinataire):
    return DestinatairesResponse(
        id=destinataire.id,
        nom=destinataire.nom,
        prenom=destinataire.prenom,
        email=destinataire.email,
        telephone=destinataire.telephone,
        adresse=destinataire.adresse
    )