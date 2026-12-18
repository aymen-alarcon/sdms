from app.modules.colis.service import ColisService
from app.modules.colis.repository import ColisRepository
from app.modules.colis.models import Colis
from app.modules.colis.schemas import ColisCreate, ColisUpdate
from app.modules.colis.mapper import ColisResponse
from app.modules.colis.mapper import to_response
from app.modules.colis.exceptions import (
    ColisNotFoundException,
    LivreurNotFoundException,
    ClientNotFoundException,
    ZoneNotFoundException,  
)

class ColisServiceImpl(ColisService):
    def __init__(self, repository: ColisRepository):
        self.repository = repository

    def create_Colis(self, data: ColisResponse):
        if(data.livreur_id is None):
            return LivreurNotFoundException("There is no Livreur with that Id")

        if(data.client_id is None):
            return ClientNotFoundException("There is no Client with that Id")

        if(data.zone_id is None):
            return ZoneNotFoundException("There is no Zone with that Id")

        colis = Colis(
            refference = data.refference,
            statut = data.statut,
            date_creation = data.date_creation,
            client_id = data.client_id,
            destinataire_id = data.destinataire_id,
            zone_id = data.zone_id,
            livreur_id = data.livreur_id
        )

        self.repository.db.create(ColisResponse)
        self.repository.db.commit()

        return to_response(colis)

    def update_Colis(self, data: ColisResponse):
        if(data.livreur_id is None):
            return LivreurNotFoundException("There is no Livreur with that Id")

        if(data.zone_id is None):
            return ZoneNotFoundException("There is no Zone with that Id")
        
        colis = Colis(
            refference = data.refference,
            statut = data.statut,
            date_creation = data.date_creation,
            destinataire_id = data.destinataire_id,
            zone_id = data.zone_id,
            livreur_id = data.livreur_id
        )

        self.repository.db.update(ColisResponse)
        self.repository.db.commit()

        return to_response(colis)

    def get_colis_by_id(self, id: int):
        colis = self.repository.db.query(Colis).filter(Colis.id == id)

        if(id is None):
            return ColisNotFoundException("There is No Colis with this ID")

        return to_response(colis)

    def get_colis_by_livreur_id(self, id: int):
        colis = self.repository.db.query(Colis).filter(Colis.livreur_id == id)

        if(id is None):
            return LivreurNotFoundException("There is No Colis for a livreur with that ID")

        return to_response(colis)        

    def get_colis_by_client_id(self, id: int):
        colis = self.repository.db.query(Colis).filter(Colis.livreur_id == id)

        if(id is None):
            return ClientNotFoundException("There is No Colis for a livreur with that ID")

        return to_response(colis)    

    def get_colis_by_zone_id(self, id: int):
        colis = self.repository.db.query(Colis).filter(Colis.zone_id == id)

        if(id is None):
            return ZoneNotFoundException("There is No Colis for with that Zone ID")

        return to_response(colis)    

    def delete(self, id: int):
        colis = self.repository.db.query(Colis).filter(Colis.id == id)

        self.repository.db.delete(colis)
        self.repository.db.commit()
