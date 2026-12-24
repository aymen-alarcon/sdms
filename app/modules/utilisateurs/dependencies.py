from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.utilisateurs.exceptions import AccessDeniedException
from app.modules.utilisateurs.models import RoleUtilisateur
from app.modules.utilisateurs.repository import UtilisateurRepository
from app.modules.utilisateurs.schemas import UtilisateurResponse
from app.modules.utilisateurs.service import UtilisateurService
from app.modules.utilisateurs.service_impl import UtilisateurServiceImpl


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="utilisateurs/login")


def get_utilisateur_service(db: Session = Depends(get_db)):
    repository = UtilisateurRepository(db)
    return UtilisateurServiceImpl(repository)


def get_current_user(token: str = Depends(oauth2_scheme), service: UtilisateurService = Depends(get_utilisateur_service)):
    return service.get_current_user(token)

def require_roles(*roles: RoleUtilisateur):
    def check_role(user: UtilisateurResponse = Depends(get_current_user)):
        if user.role not in roles:
            raise AccessDeniedException()
        return user

    return check_role


require_gestionnaire = require_roles(RoleUtilisateur.GESTIONNAIRE)
require_livreur = require_roles(RoleUtilisateur.LIVREUR)
require_client = require_roles(RoleUtilisateur.CLIENT)
