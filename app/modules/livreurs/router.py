from fastapi import APIRouter, Depends
from app.modules.utilisateurs.dependencies import require_roles
from app.modules.utilisateurs.models import RoleUtilisateur
from app.modules.livreurs.schemas import (
    LivreurCreate,
    LivreurUpdate,
    LivreurResponse
)
from app.modules.livreurs.service import LivreurService
from app.modules.livreurs.dependencies import get_livreur_service

router = APIRouter(prefix="/livreur", tags=["Livreur"])

@router.post("/", response_model=LivreurResponse, status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def create_livreur(data: LivreurCreate, service: LivreurService = Depends(get_livreur_service)):
    return service.create(data)

@router.patch("/{client_id}", response_model=LivreurResponse, status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def update_livreur(client_id: int, data: LivreurUpdate, service:LivreurService = Depends(get_livreur_service)):
    return service.update(client_id, data)

@router.get("/{client_id}", response_model=list[LivreurResponse], status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def get_Livreur_by_id(client_id: int, service:LivreurService = Depends(get_livreur_service)):
    return service.get_by_id(client_id)

@router.get("/", response_model=list[LivreurResponse], status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def get_all_Livreurs(service: LivreurService = Depends(get_livreur_service)):
    return service.get_all()

@router.delete("/{client_id}", response_model=LivreurResponse, status_code=201, dependencies=[Depends(require_roles(RoleUtilisateur.GESTIONNAIRE))])
def delete_Livreur(client_id: int, service: LivreurService = Depends(get_livreur_service)):
    return service.delete(client_id)