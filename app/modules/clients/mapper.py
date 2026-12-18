from app.modules.clients.models import Client
from app.modules.clients.schemas import ClientResponse


def to_response(client: Client):
    
    return ClientResponse(
        id=client.id,
        nom=client.nom,
        prenom=client.prenom,
        email=client.email,
        telephone=client.telephone,
        adresse=client.adresse
    )