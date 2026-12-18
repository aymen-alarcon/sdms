from abc import ABC, abstractmethod
from app.modules.destinataires.schemas import DestinatairesCreate, DestinatairesUpdate

class ColisService(ABC):

    @abstractmethod
    def create(self, data: DestinatairesCreate):
        pass

    @abstractmethod
    def delete(self, id: int):
        pass

    @abstractmethod
    def update(self, id: int, data: DestinatairesUpdate):
        pass

    @abstractmethod
    def get_by_id(self, id: int):
        pass

    @abstractmethod
    def get_by_livreur_id(self, id: int):
        pass

    @abstractmethod
    def get_by_client_id(self, id: int):
        pass

    @abstractmethod
    def get_all(self):
        pass