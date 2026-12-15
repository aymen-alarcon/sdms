from sqlalchemy.orm import Session
from app.modules.clients.models import Client


class ClientRepository:

    def __init__(self, db: Session):
        self.db = db

    def create(self, client: Client):
        self.db.add(client)
        self.db.flush()
        return client

    def get_all(self):
        return self.db.query(Client).all()

    def get_by_id(self, client_id: int):
        return self.db.query(Client).filter(
            Client.id == client_id
        ).first()

    def get_by_email(self, email: str):
        return self.db.query(Client).filter(
            Client.email == email
        ).first()

    def update(self, client: Client):
        self.db.flush()
        return client

    def delete(self, client: Client):
        self.db.delete(client)
        self.db.flush()