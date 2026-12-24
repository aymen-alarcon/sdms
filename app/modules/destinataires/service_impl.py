from app.modules.destinataires.service import DestinataireService
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.destinataires.models import Destinataire
from app.modules.destinataires.schemas import DestinatairesCreate, DestinatairesUpdate
from app.modules.destinataires.mapper import to_response
from app.modules.destinataires.exceptions import DestinataireNotFoundException


class DestinataireServiceImpl(DestinataireService):

    def __init__(self, repository: DestinataireRepository):
        self.repository = repository

    def create(self, data: DestinatairesCreate):
        destinataire = Destinataire(
            id = data.id,
            nom = data.nom,
            prenom = data.prenom,
            telephone = data.telephone,
            adresse = data.adresse
        )

        self.repository.create(destinataire)
        self.repository.db.commit()

        return to_response(destinataire)

    def get_all(self):
        destinataires = self.repository.get_all()
        results = []

        for destinataire in destinataires:
            results.append(to_response(destinataire))

        return results

    def get_by_id(self, destinataire_id: int):
        destinataire = self.repository.get_by_id(destinataire_id)

        if destinataire is None:
            raise DestinataireNotFoundException("destinataire not found")

        return to_response(destinataire)

    def update(self, destinataire_id, data: DestinatairesUpdate):
        destinataire = self.repository.get_by_id(destinataire_id)

        if destinataire is None:
            raise DestinataireNotFoundException("destinataire not found")

        if data.nom is not None:
            destinataire.nom == data.nom

        if data.prenom is not None:
            destinataire.prenom == data.prenom

        if data.telephone is not None:
            destinataire.telephone == data.telephone

        self.repository.update(destinataire)
        self.repository.db.commit()

        return to_response(destinataire)

    def delete(self, destinataire_id):
        destinataire = self.repository.get_by_id(destinataire_id)

        if destinataire is None:
            raise DestinataireNotFoundException("destinataire not found")

        self.repository.delete(destinataire)
        self.repository.db.commit()