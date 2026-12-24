from abc import ABC, abstractmethod
from app.modules.historiques.schemas import HistoriqueCreate


class HistoriqueService(ABC):

    @abstractmethod
    def create(self, data: HistoriqueCreate):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_id(self, historique_id: int):
        pass

    @abstractmethod
    def get_by_colis_id(self, colis_id: int):
        pass