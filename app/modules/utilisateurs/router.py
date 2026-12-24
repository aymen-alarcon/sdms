from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm

from app.modules.utilisateurs.dependencies import (get_utilisateur_service, get_current_user)
from app.modules.utilisateurs.schemas import (UtilisateurCreate, UtilisateurLogin, UtilisateurResponse, TokenResponse, UtilisateurUpdate)
from app.modules.utilisateurs.service import UtilisateurService

router = APIRouter(prefix="/utilisateurs", tags=["Utilisateurs"])

@router.post("/login", response_model=TokenResponse)
def login(form: OAuth2PasswordRequestForm = Depends(), service: UtilisateurService = Depends(get_utilisateur_service),):
    data = UtilisateurLogin(email=form.username, password=form.password)
    return service.login(data)

@router.get("/me", response_model=UtilisateurResponse)
def me(user: UtilisateurResponse = Depends(get_current_user)):
    return user

@router.post("/", response_model=UtilisateurResponse, status_code=201)
def create_utilisateur(data: UtilisateurCreate, service: UtilisateurService = Depends(get_utilisateur_service)):
    return service.create(data)


@router.get("/", response_model=list[UtilisateurResponse])
def get_all_utilisateurs(service: UtilisateurService = Depends(get_utilisateur_service),):
    return service.get_all()


@router.get("/{id}", response_model=UtilisateurResponse)
def get_utilisateur(id: int, service: UtilisateurService = Depends(get_utilisateur_service),):
    return service.get_by_id(id)

@router.patch("/{id}", response_model=UtilisateurResponse)
def update_utilisateur(id: int, data: UtilisateurUpdate, service: UtilisateurService = Depends(get_utilisateur_service),):
    return service.update(id, data)