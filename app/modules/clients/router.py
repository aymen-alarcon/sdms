from fastapi import APIRouter, Depends
from app.modules.utilisateurs.dependencies import require_roles
from app.modules.utilisateurs.models import RoleUtilisateur
from app.modules.clients.schemas import (
    ClientCreate,
    ClientUpdate,
    ClientResponse
)
from app.modules.clients.service import ClientService
from app.modules.clients.dependencies import get_client_service


router = APIRouter(prefix="/clients", tags=["Clients"])


@router.post("/", response_model=ClientResponse, status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def create_client(
    data: ClientCreate,
    service: ClientService = Depends(get_client_service)
):
    return service.create(data)


@router.get("/", response_model=list[ClientResponse], dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def get_clients(
    service: ClientService = Depends(get_client_service)
):
    return service.get_all()


@router.get("/{client_id}", response_model=ClientResponse, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def get_client(
    client_id: int,
    service: ClientService = Depends(get_client_service)
):
    return service.get_by_id(client_id)


@router.patch("/{client_id}", response_model=ClientResponse, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def update_client(
    client_id: int,
    data: ClientUpdate,
    service: ClientService = Depends(get_client_service)
):
    return service.update(client_id, data)


@router.delete("/{client_id}", status_code=204, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def delete_client(
    client_id: int,
    service: ClientService = Depends(get_client_service)
):
    service.delete(client_id)