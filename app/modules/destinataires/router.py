from fastapi import APIRouter, Depends

from app.modules.destinataires.schemas import (
    DestinatairesCreate,
    DestinatairesUpdate,
    DestinatairesResponse
)
from app.modules.destinataires.service import DestinataireService
from app.modules.destinataires.dependencies import get_destinataire_service

router = APIRouter(prefix="/destinataire", tags=["Destinataire"])

@router.post("/", response_model=DestinatairesResponse, status_code=201)
def create_destinataire(data: DestinatairesCreate, service:DestinataireService = Depends(get_destinataire_service)):
    return service.create(data)

@router.patch("/{client_id}", response_model=DestinatairesResponse, status_code=201)
def update_destinataire(client_id: int, data:DestinatairesUpdate, service:DestinataireService = Depends(get_destinataire_service)):
    return service.update(client_id, data)

@router.get("/{client_id}", response_model=DestinataireService, status_code=201)
def get_destinataire_by_id(client_id: int, service:DestinataireService = Depends(get_destinataire_service)):
    return service.get_by_id(client_id)

@router.get("/", response_model=DestinataireService, status_code=201)
def get_all_destinataires(service: DestinataireService = Depends(get_destinataire_service)):
    return service.get_all()

@router.delete("/{client_id}", response_model=DestinataireService, status_code=201)
def delete_destinataire(client_id: int, service: DestinataireService = Depends(get_destinataire_service)):
    return service.delete(client_id)