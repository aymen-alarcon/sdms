from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.historiques.repository import HistoriqueRepository
from app.modules.historiques.service_impl import HistoriqueServiceImpl


def get_historique_service(db: Session = Depends(get_db)):
    repository = HistoriqueRepository(db)
    service = HistoriqueServiceImpl(repository)

    return service