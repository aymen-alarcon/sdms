from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.colis.repository import ColisRepository
from app.modules.colis.service_impl import ColisServiceImpl


def get_Colis_service(db: Session = Depends(get_db)):
    repository = ColisRepository(db)
    service = ColisServiceImpl(repository)

    return service