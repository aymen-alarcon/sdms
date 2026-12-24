from fastapi import Depends
from sqlalchemy.orm import Session
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.database import get_db
from app.modules.utilisateurs.exceptions import AccessDeniedException
from app.modules.utilisateurs.models import RoleUtilisateur
from app.modules.utilisateurs.repository import UtilisateurRepository
from app.modules.utilisateurs.schemas import UtilisateurResponse
from app.modules.utilisateurs.service import UtilisateurService
from app.modules.utilisateurs.service_impl import UtilisateurServiceImpl


bearer_scheme = HTTPBearer()

def get_utilisateur_service(db: Session = Depends(get_db)):
    repository = UtilisateurRepository(db)
    return UtilisateurServiceImpl(repository)

def get_current_user(credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme), service: UtilisateurService = Depends(get_utilisateur_service)):
    if credentials is None:
        raise AccessDeniedException()

    return service.get_current_user(credentials.credentials)

def require_roles(*roles: RoleUtilisateur):
    def check_role(user: UtilisateurResponse = Depends(get_current_user)):
        if user.role not in roles:
            raise AccessDeniedException()
        return user

    return check_role

require_gestionnaire = require_roles(RoleUtilisateur.GESTIONNAIRE)
require_livreur = require_roles(RoleUtilisateur.LIVREUR)
require_client = require_roles(RoleUtilisateur.CLIENT)
