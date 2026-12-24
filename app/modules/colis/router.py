from fastapi import APIRouter, Depends
from app.modules.utilisateurs.dependencies import require_roles
from app.modules.utilisateurs.models import RoleUtilisateur
from app.modules.colis.schemas import (
    ColisCreate,
    ColisUpdate,
    ColisResponse
)
from app.modules.colis.service import ColisService
from app.modules.colis.dependencies import get_Colis_service

router = APIRouter(prefix="/Colis", tags=["Colis"])

@router.post("/", response_model=ColisResponse, status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def create_colis(data: ColisCreate, service: ColisService = Depends(get_Colis_service)):
    return service.create(data)

@router.get("/", response_model=list[ColisResponse], status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def get_all_colis(service: ColisService= Depends(get_Colis_service)):
    return service.get_all()

@router.get("/{id}", response_model=ColisResponse, status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def get_colis_by_id(id: int, service: ColisService= Depends(get_Colis_service)):
    return service.get_by_id(id)

@router.get("/{client_id}", response_model=list[ColisResponse], status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def get_colis_by_client_id(client_id: int, service: ColisService= Depends(get_Colis_service)):
    return service.get_by_client_id(client_id)

@router.get("/{livreur_id}", response_model=list[ColisResponse], status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def get_colis_by_livreur_id(livreur_id: int, service: ColisService= Depends(get_Colis_service)):
    return service.get_by_livreur_id(livreur_id)

@router.patch("/{id}", response_model=ColisResponse, status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def update_colis(id: int, data: ColisUpdate, service: ColisService= Depends(get_Colis_service)):
    return service.update(id, data)

@router.delete("/{id}", response_model=ColisResponse, status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def delete_colis(id: int, service: ColisService= Depends(get_Colis_service)):
    service.delete(id)