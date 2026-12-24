from fastapi import APIRouter, Depends

from app.modules.utilisateurs.schemas import (
    UtilisateurCreate,
    UtilisateurLogin,
    UtilisateurResponse,
    UtilisateurUpdate,
    TokenResponse,
)
from app.modules.utilisateurs.dependencies import require_roles
from app.modules.utilisateurs.models import RoleUtilisateur
from app.modules.utilisateurs.service import UtilisateurService
from app.modules.utilisateurs.models import RoleUtilisateur

from app.modules.utilisateurs.dependencies import (
    get_utilisateur_service,
    get_current_user,
    require_roles,
)

router = APIRouter(
    prefix="/utilisateurs",
    tags=["Utilisateurs"]
)


@router.post("/login", response_model=TokenResponse)
def login(
    data: UtilisateurLogin,
    service: UtilisateurService = Depends(get_utilisateur_service)
):
    return service.login(data)


@router.get("/me", response_model=UtilisateurResponse)
def me(
    user: UtilisateurResponse = Depends(get_current_user)
):
    return user


@router.post("/", response_model=UtilisateurResponse, status_code=201)
def create_utilisateur(
    data: UtilisateurCreate,
    service: UtilisateurService = Depends(get_utilisateur_service),
    user: UtilisateurResponse = Depends(
        require_roles(RoleUtilisateur.GESTIONNAIRE)
    )
):
    return service.create(data)


@router.get("/", response_model=list[UtilisateurResponse])
def get_all_utilisateurs(
    service: UtilisateurService = Depends(get_utilisateur_service),
    user: UtilisateurResponse = Depends(
        require_roles(RoleUtilisateur.GESTIONNAIRE)
    )
):
    return service.get_all()


@router.get("/{id}", response_model=UtilisateurResponse)
def get_utilisateur_by_id(
    id: int,
    service: UtilisateurService = Depends(get_utilisateur_service),
    user: UtilisateurResponse = Depends(
        require_roles(RoleUtilisateur.GESTIONNAIRE)
    )
):
    return service.get_by_id(id)


@router.put("/{id}", response_model=UtilisateurResponse)
def update_utilisateur(
    id: int,
    data: UtilisateurUpdate,
    service: UtilisateurService = Depends(get_utilisateur_service),
    user: UtilisateurResponse = Depends(
        require_roles(RoleUtilisateur.GESTIONNAIRE)
    )
):
    return service.update(id, data)