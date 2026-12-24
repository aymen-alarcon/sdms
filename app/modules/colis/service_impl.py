from app.modules.colis.service import ColisService
from app.modules.colis.repository import ColisRepository
from app.modules.colis.models import Colis
from app.modules.colis.schemas import ColisCreate, ColisUpdate
from app.modules.colis.mapper import to_response

from app.modules.clients.repository import ClientRepository
from app.modules.zones.repository import ZoneRepository
from app.modules.livreurs.repository import LivreurRepository
from app.modules.destinataires.repository import DestinataireRepository

from app.modules.colis.exceptions import (
    ColisNotFoundException,
    LivreurNotFoundException,
    ClientNotFoundException,
    ZoneNotFoundException,
    DestinataireNotFoundException
)


class ColisServiceImpl(ColisService):

    def __init__(self, repository: ColisRepository):
        self.repository = repository
        self.client_repository = ClientRepository(repository.db)
        self.zone_repository = ZoneRepository(repository.db)
        self.livreur_repository = LivreurRepository(repository.db)
        self.destinataire_repository = DestinataireRepository(repository.db)

    def create(self, data: ColisCreate):

        client = self.client_repository.get_by_id(data.client_id)

        if client is None:
            raise ClientNotFoundException("Client not found")

        destinataire = self.destinataire_repository.get_by_id(
            data.destinataire_id
        )

        if destinataire is None:
            raise DestinataireNotFoundException("Destinataire not found")

        zone = self.zone_repository.get_by_id(data.zone_id)

        if zone is None:
            raise ZoneNotFoundException("Zone not found")

        if data.livreur_id is not None:
            livreur = self.livreur_repository.get_by_id(data.livreur_id)

            if livreur is None:
                raise LivreurNotFoundException("Livreur not found")

        colis = Colis(
            reference=data.reference,
            client_id=data.client_id,
            destinataire_id=data.destinataire_id,
            zone_id=data.zone_id,
            livreur_id=data.livreur_id
        )

        self.repository.create(colis)
        self.repository.db.commit()

        return to_response(colis)

    def get_all(self):
        colis_list = self.repository.get_all()
        results = []

        for colis in colis_list:
            results.append(to_response(colis))

        return results

    def get_by_id(self, colis_id: int):
        colis = self.repository.get_by_id(colis_id)

        if colis is None:
            raise ColisNotFoundException("Colis not found")

        return to_response(colis)

    def get_by_livreur_id(self, livreur_id: int):
        colis_list = self.repository.get_by_livreur_id(livreur_id)
        results = []

        for colis in colis_list:
            results.append(to_response(colis))

        return results

    def get_by_client_id(self, client_id: int):
        colis_list = self.repository.get_by_client_id(client_id)
        results = []

        for colis in colis_list:
            results.append(to_response(colis))

        return results

    def get_by_zone_id(self, zone_id: int):
        colis_list = self.repository.get_by_zone_id(zone_id)
        results = []

        for colis in colis_list:
            results.append(to_response(colis))

        return results

    def update(self, colis_id: int, data: ColisUpdate):
        colis = self.repository.get_by_id(colis_id)

        if colis is None:
            raise ColisNotFoundException("Colis not found")

        if data.reference is not None:
            colis.reference = data.reference

        if data.destinataire_id is not None:
            destinataire = self.destinataire_repository.get_by_id(
                data.destinataire_id
            )

            if destinataire is None:
                raise DestinataireNotFoundException("Destinataire not found")

            colis.destinataire_id = data.destinataire_id

        if data.zone_id is not None:
            zone = self.zone_repository.get_by_id(data.zone_id)

            if zone is None:
                raise ZoneNotFoundException("Zone not found")

            colis.zone_id = data.zone_id

        if data.livreur_id is not None:
            livreur = self.livreur_repository.get_by_id(data.livreur_id)

            if livreur is None:
                raise LivreurNotFoundException("Livreur not found")

            colis.livreur_id = data.livreur_id

        self.repository.update(colis)
        self.repository.db.commit()

        return to_response(colis)

    def delete(self, colis_id: int):
        colis = self.repository.get_by_id(colis_id)

        if colis is None:
            raise ColisNotFoundException("Colis not found")

        self.repository.delete(colis)
        self.repository.db.commit()