from app.modules.clients.service import ClientService
from app.modules.clients.repository import ClientRepository
from app.modules.clients.models import Client
from app.modules.clients.schemas import ClientCreate, ClientUpdate
from app.modules.clients.mapper import to_response
from app.modules.clients.exceptions import (
    ClientNotFoundException,
    EmailAlreadyExistsException
)


class ClientServiceImpl(ClientService):

    def __init__(self, repository: ClientRepository):
        self.repository = repository

    def create(self, data: ClientCreate):
        existing = self.repository.get_by_email(data.email)

        if existing:
            raise EmailAlreadyExistsException("Email already exists")

        client = Client(
            nom=data.nom,
            prenom=data.prenom,
            email=data.email,
            telephone=data.telephone,
            adresse=data.adresse
        )

        self.repository.create(client)
        self.repository.db.commit()

        return to_response(client)

    def get_all(self):
        clients = self.repository.get_all()
        result = []

        for client in clients:
            result.append(to_response(client))

        return result

    def get_by_id(self, client_id: int):
        client = self.repository.get_by_id(client_id)

        if client is None:
            raise ClientNotFoundException("Client not found")

        return to_response(client)

    def update(self, client_id: int, data: ClientUpdate):
        client = self.repository.get_by_id(client_id)

        if client is None:
            raise ClientNotFoundException("Client not found")

        if data.email is not None:
            existing = self.repository.get_by_email(data.email)

            if existing and existing.id != client_id:
                raise EmailAlreadyExistsException("Email already exists")

            client.email = data.email

        if data.nom is not None:
            client.nom = data.nom

        if data.prenom is not None:
            client.prenom = data.prenom

        if data.telephone is not None:
            client.telephone = data.telephone

        if data.adresse is not None:
            client.adresse = data.adresse

        self.repository.update(client)
        self.repository.db.commit()

        return to_response(client)

    def delete(self, client_id: int):
        client = self.repository.get_by_id(client_id)

        if client is None:
            raise ClientNotFoundException("Client not found")

        self.repository.delete(client)
        self.repository.db.commit()