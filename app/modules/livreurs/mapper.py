from app.modules.livreurs.models import Livreur
from app.modules.livreurs.schemas import LivreurResponse


def to_response(livreur: Livreur):
    return LivreurResponse(
        id=livreur.id,
        nom=livreur.nom,
        prenom=livreur.prenom,
        email=livreur.email,
        telephone=livreur.telephone,
        adresse=livreur.adresse
    )