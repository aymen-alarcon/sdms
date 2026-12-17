from enum import Enum


class StatutColis(str, Enum):
    CREE = "CREE"
    ASSIGNE = "ASSIGNE"
    EN_COURS = "EN_COURS"
    LIVRE = "LIVRE"
    ECHEC = "ECHEC"
    ANNULE = "ANNULE"