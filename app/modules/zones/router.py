from fastapi import APIRouter, Depends

from app.modules.zones.schemas import (
    ZoneCreate,
    ZoneUpdate,
    ZoneResponse
)
from app.modules.zones.service import zoneService
from app.modules.zones.dependencies import get_zone_service

router = APIRouter(prefix="/Zone", tags=["Zone"])

@router.post("/", response_model=ZoneResponse, status_code=201)
def create_zone(data: ZoneCreate, service: zoneService = Depends(get_zone_service)):
    return service.create(data)

@router.patch("/{client_id}", response_model=ZoneResponse, status_code=201)
def update_zone(client_id: int, data: ZoneUpdate, service:zoneService = Depends(get_zone_service)):
    return service.update(client_id, data)

@router.get("/{client_id}", response_model=list[ZoneResponse], status_code=201)
def get_zone_by_id(client_id: int, service:zoneService = Depends(get_zone_service)):
    return service.get_by_id(client_id)

@router.get("/", response_model=list[ZoneResponse], status_code=201)
def get_all_zones(service: zoneService = Depends(get_zone_service)):
    return service.get_all()

@router.delete("/{client_id}", response_model=ZoneResponse, status_code=201)
def delete_Zone(client_id: int, service: zoneService = Depends(get_zone_service)):
    return service.delete(client_id)