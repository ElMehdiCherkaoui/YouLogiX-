from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import pagination_params
from app.modules.zones.schemas import ZoneCreate, ZoneResponse, ZoneUpdate
from app.modules.zones.service import ZoneService

router = APIRouter(prefix="/zones", tags=["Zones"])

def get_zone_service(db: Session = Depends(get_db)):
    return ZoneService(db)

@router.get("/", response_model=list[ZoneResponse])
def list_zones(pagination: dict = Depends(pagination_params),service: ZoneService = Depends(get_zone_service),):
    return service.get_all_zones(pagination)

@router.get("/{zone_id}", response_model=ZoneResponse)
def get_zone(zone_id: int, service: ZoneService = Depends(get_zone_service)):
    return service.get_zone(zone_id)

@router.post("/", response_model=ZoneResponse, status_code=status.HTTP_201_CREATED)
def create_zone(payload: ZoneCreate, service: ZoneService = Depends(get_zone_service)):
    return service.create_zone(payload)

@router.patch("/{zone_id}", response_model=ZoneResponse)
def update_zone(zone_id: int, payload: ZoneUpdate, service: ZoneService = Depends(get_zone_service),):
    return service.update_zone(zone_id, payload)

@router.delete("/{zone_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_zone(zone_id: int, service: ZoneService = Depends(get_zone_service)):
    service.delete_zone(zone_id)