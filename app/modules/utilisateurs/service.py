from abc import ABC, abstractmethod

from app.modules.utilisateurs.schemas import (UtilisateurCreate, UtilisateurLogin, UtilisateurResponse, UtilisateurUpdate,TokenResponse)

class UtilisateurService(ABC):
    @abstractmethod
    def create(self, data: UtilisateurCreate) :
        pass

    @abstractmethod
    def get_by_id(self, id: int) :
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def login(self, data: UtilisateurLogin) :
        pass

    @abstractmethod
    def get_current_user(self, token: str) :
        pass

    @abstractmethod
    def update(self, id: int, data: UtilisateurUpdate):
        pass