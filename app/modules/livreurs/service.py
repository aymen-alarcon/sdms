from abc import ABC, abstractmethod
from app.modules.livreurs.schemas import LivreurCreate, LivreurUpdate

class LivreurService(ABC):
    @abstractmethod
    def create(self, data: LivreurCreate):
        pass

    @abstractmethod
    def update(self, livreur_id: int, data: LivreurUpdate):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_id(self, livreur_id: int):
        pass

    @abstractmethod
    def delete(self, livreur_id: int):
        pass