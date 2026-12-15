from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.clients.repository import ClientRepository
from app.modules.clients.service_impl import ClientServiceImpl


def get_client_service(db: Session = Depends(get_db)):
    repository = ClientRepository(db)
    service = ClientServiceImpl(repository)

    return service