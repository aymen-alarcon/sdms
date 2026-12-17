from abc import ABC, abstractmethod
from app.modules.destinataires.schemas import DestinatairesCreate, DestinatairesUpdate

class DestinataireService(ABC):
    @abstractmethod
    def create(self, data: DestinatairesCreate):
        pass

    @abstractmethod
    def update(self, destinataire_id: int, data: DestinatairesUpdate):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_id(self, destinataire_id: int):
        pass

    @abstractmethod
    def delete(self, destinataire_id: int):
        pass