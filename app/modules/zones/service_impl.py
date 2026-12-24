from app.modules.zones.service import zoneService
from app.modules.zones.repository import ZoneRepository
from app.modules.zones.models import Zone
from app.modules.zones.schemas import ZoneCreate, ZoneUpdate
from app.modules.zones.mapper import to_response
from app.modules.zones.exceptions import ZoneNotFoundException

class ZoneServiceImpl(zoneService):

    def __init__(self, repository: ZoneRepository):
        self.repository = repository

    def create(self, data=ZoneCreate):
        zone = Zone(
            id = data.id,
            nom = data.nom,
            code_postal = data.code_postal
        )

        self.repository.create(zone)
        self.repository.db.commit()

        return to_response(zone)

    def get_all(self):
        zones = self.repository.get_all()
        results = []

        for zone in zones:
            results.append(to_response(zone))

        return results

    def get_by_id(self, zone_id: int):
        zone = self.repository.get_by_id(zone_id)

        if zone is None:
            raise ZoneNotFoundException("zone not found")

        return to_response(zone)

    def update(self, zone_id, data: ZoneUpdate):
        zone = self.repository.get_by_id(zone_id)

        if zone is None:
            raise ZoneNotFoundException("zone not found")

        if data.nom is not None:
            zone.nom == data.nom

        if data.code_postal is not None:
            zone.code_postal == data.code_postal

        self.repository.update(zone)
        self.repository.db.commit()

        return to_response(zone)

    def delete(self, zone_id):
        zone = self.repository.get_by_id(zone_id)

        if zone is None:
            raise ZoneNotFoundException("zone not found")

        self.repository.delete(zone)
        self.repository.db.commit()