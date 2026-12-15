from abc import ABC, abstractmethod
from app.modules.clients.schemas import ClientCreate, ClientUpdate


class ClientService(ABC):

    @abstractmethod
    def create(self, data: ClientCreate):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_id(self, client_id: int):
        pass

    @abstractmethod
    def update(self, client_id: int, data: ClientUpdate):
        pass

    @abstractmethod
    def delete(self, client_id: int):
        pass