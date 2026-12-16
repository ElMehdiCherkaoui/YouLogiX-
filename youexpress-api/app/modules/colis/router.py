from typing import Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import pagination_params
from app.modules.colis.schemas import (
    ColisCreate,
    ColisResponse,
    ColisStatutUpdate,
    ColisUpdate,
    HistoriqueStatutResponse,
)
from app.modules.colis.service import ColisService

router = APIRouter(prefix="/colis", tags=["Colis"])


def get_colis_service(db: Session = Depends(get_db)):
    return ColisService(db)


@router.get("/", response_model=list[ColisResponse])
def list_colis(statut: Optional[str] = None,id_zone: Optional[int] = None,id_client: Optional[int] = None,id_livreur: Optional[int] = None,pagination: dict = Depends(pagination_params),service: ColisService = Depends(get_colis_service),):
    return service.get_all_colis(pagination, statut, id_zone, id_client, id_livreur)


@router.get("/{colis_id}", response_model=ColisResponse)
def get_colis(colis_id: int, service: ColisService = Depends(get_colis_service)):
    return service.get_colis(colis_id)


@router.get("/{colis_id}/historique", response_model=list[HistoriqueStatutResponse])
def get_colis_historique(colis_id: int, service: ColisService = Depends(get_colis_service)):
    return service.get_colis_historique(colis_id)


@router.post("/", response_model=ColisResponse, status_code=201)
def create_colis(payload: ColisCreate, service: ColisService = Depends(get_colis_service)):
    return service.create_colis(payload)


@router.patch("/{colis_id}", response_model=ColisResponse)
def update_colis(colis_id: int,payload: ColisUpdate,service: ColisService = Depends(get_colis_service),):
    return service.update_colis(colis_id, payload)


@router.patch("/{colis_id}/statut", response_model=ColisResponse)
def update_colis_statut(colis_id: int,payload: ColisStatutUpdate,service: ColisService = Depends(get_colis_service),):
    return service.update_statut(colis_id, payload)


@router.delete("/{colis_id}", status_code=204)
def delete_colis(colis_id: int, service: ColisService = Depends(get_colis_service)):
    service.delete_colis(colis_id)