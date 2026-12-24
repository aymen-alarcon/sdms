from app.modules.livreurs.service import LivreurService
from app.modules.livreurs.repository import LivreurRepository
from app.modules.livreurs.models import Livreur
from app.modules.livreurs.schemas import LivreurCreate, LivreurUpdate
from app.modules.livreurs.mapper import to_response
from app.modules.zones.repository import ZoneRepository
from app.modules.livreurs.exceptions import (LivreurNotFoundException, ZoneNotFoundException)

class LivreurServiceImpl(LivreurService):

    def __init__(self, repository: LivreurRepository):
        self.repository = repository
        self.zone_repository = ZoneRepository(repository.db)

    def create(self, data: LivreurCreate):
        zone = self.zone_repository.get_by_id(data.zone_id)

        if zone is None:
            raise ZoneNotFoundException("Zone not found")

        livreur = Livreur(
            nom=data.nom,
            prenom=data.prenom,
            telephone=data.telephone,
            zone_id=data.zone_id
        )

        self.repository.create(livreur)
        self.repository.db.commit()

        return to_response(livreur)
    
    def get_all(self):
        livreurs = self.repository.get_all()
        results = []

        for livreur in livreurs:
            results.append(to_response(livreur))

        return results

    def get_by_id(self, livreur_id: int):
        livreur = self.repository.get_by_id(livreur_id)

        if livreur is None:
            raise LivreurNotFoundException("livreur not found")

        return to_response(livreur)

    def update(self, livreur_id, data: LivreurUpdate):
        livreur = self.repository.get_by_id(livreur_id)

        if livreur is None:
            raise LivreurNotFoundException("livreur not found")

        if data.nom is not None:
            livreur.nom = data.nom

        if data.prenom is not None:
            livreur.prenom = data.prenom

        if data.telephone is not None:
            livreur.telephone = data.telephone

        self.repository.update(livreur)
        self.repository.db.commit()

        return to_response(livreur)

    def delete(self, livreur_id):
        livreur = self.repository.get_by_id(livreur_id)

        if livreur is None:
            raise LivreurNotFoundException("livreur not found")

        self.repository.delete(livreur)
        self.repository.db.commit()