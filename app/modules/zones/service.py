from abc import ABC, abstractmethod
from app.modules.zones.schemas import ZoneCreate, ZoneUpdate

class zoneService(ABC):
    @abstractmethod
    def create(self, data: ZoneCreate):
        pass

    @abstractmethod
    def update(self, zone_id: int, data: ZoneUpdate):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def get_by_id(self, zone_id: int):
        pass

    @abstractmethod
    def delete(self, zone_id: int):
        pass