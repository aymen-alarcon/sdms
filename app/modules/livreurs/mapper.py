from .models import Livreur
from .schemas import LivreurResponse


def to_response(livreur: Livreur):
    return LivreurResponse(
        id=livreur.id,
        nom=livreur.nom,
        prenom=livreur.prenom,
        telephone=livreur.telephone,
        zone_id=livreur.zone_id
    )