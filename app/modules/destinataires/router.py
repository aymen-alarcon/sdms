from fastapi import APIRouter, Depends
from app.modules.utilisateurs.dependencies import require_roles
from app.modules.utilisateurs.models import RoleUtilisateur
from app.modules.destinataires.schemas import (
    DestinatairesCreate,
    DestinatairesUpdate,
    DestinatairesResponse
)
from app.modules.destinataires.service import DestinataireService
from app.modules.destinataires.dependencies import get_destinataire_service

router = APIRouter(prefix="/destinataire", tags=["Destinataire"])

@router.post("/", response_model=DestinatairesResponse, status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def create_destinataire(data: DestinatairesCreate, service:DestinataireService = Depends(get_destinataire_service)):
    return service.create(data)

@router.patch("/{destinataire_id}", response_model=DestinatairesResponse, status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def update_destinataire(destinataire_id: int, data:DestinatairesUpdate, service:DestinataireService = Depends(get_destinataire_service)):
    return service.update(destinataire_id, data)

@router.get("/{destinataire_id}", response_model=DestinatairesResponse, status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def get_destinataire_by_id(destinataire_id: int, service:DestinataireService = Depends(get_destinataire_service)):
    return service.get_by_id(destinataire_id)

@router.get("/", response_model=list[DestinatairesResponse], status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def get_all_destinataires(service: DestinataireService = Depends(get_destinataire_service)):
    return service.get_all()

@router.delete("/{destinataire_id}", response_model=DestinatairesResponse, status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def delete_destinataire(destinataire_id: int, service: DestinataireService = Depends(get_destinataire_service)):
    return service.delete(destinataire_id)