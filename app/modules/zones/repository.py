from sqlalchemy.orm import Session
from app.modules.zones.models import Zone

class ZoneRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, zone: Zone):
        self.db.add(zone)
        self.db.flush()
        return zone

    def get_all(self):
        return self.db.query(Zone).all()

    def get_by_id(self, zone_id: int):
        return self.db.query(Zone).filter(Zone.id == zone_id).first()

    def get_by_code_postal(self, code_postal: int):
        return self.db.query(Zone).filter(Zone.code_postal == code_postal).first()

    def update(self, zone: Zone):
        self.db.flush()
        return zone

    def delete(self, zone: Zone):
        self.db.delete(zone)
        self.db.flush()