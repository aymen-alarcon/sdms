from fastapi import APIRouter, Depends

from app.modules.historiques.schemas import (
    HistoriqueCreate,
    HistoriqueResponse,
)
from app.modules.historiques.service import HistoriqueService
from app.modules.historiques.dependencies import get_historique_service

router = APIRouter(prefix="/historiques", tags=["Historiques"])


@router.post("/", response_model=HistoriqueResponse, status_code=201)
def create_historique(
    data: HistoriqueCreate,
    service: HistoriqueService = Depends(get_historique_service),
):
    return service.create(data)


@router.get("/", response_model=list[HistoriqueResponse], status_code=200)
def get_all_historiques(
    service: HistoriqueService = Depends(get_historique_service),
):
    return service.get_all()


@router.get("/{id}", response_model=HistoriqueResponse, status_code=200)
def get_historique_by_id(
    id: int,
    service: HistoriqueService = Depends(get_historique_service),
):
    return service.get_by_id(id)


@router.get("/colis/{colis_id}", response_model=list[HistoriqueResponse], status_code=200)
def get_historiques_by_colis_id(
    colis_id: int,
    service: HistoriqueService = Depends(get_historique_service),
):
    return service.get_by_colis_id(colis_id)
