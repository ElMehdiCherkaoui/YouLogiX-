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
def list_colis(
    statut: Optional[str] = None,
    id_zone: Optional[int] = None,
    id_client: Optional[int] = None,
    id_destinataire: Optional[int] = None,
    id_livreur: Optional[int] = None,
    ville_destination: Optional[str] = None,
    priorite: Optional[str] = None,
    pagination: dict = Depends(pagination_params),
    service: ColisService = Depends(get_colis_service),
):
    return service.get_all_colis(
        pagination,
        statut,
        id_zone,
        id_client,
        id_destinataire,
        id_livreur,
        ville_destination,
        priorite,
    )


@router.get("/stock", response_model=list[ColisResponse])
def list_stock(
    pagination: dict = Depends(pagination_params),
    service: ColisService = Depends(get_colis_service),
):
    return service.get_stock(pagination)


@router.get("/livreur/{livreur_id}/tour", response_model=list[ColisResponse])
def get_livreur_tour(
    livreur_id: int,
    pagination: dict = Depends(pagination_params),
    service: ColisService = Depends(get_colis_service),
):
    return service.get_livreur_tour(livreur_id, pagination)


@router.get("/livreur/{livreur_id}", response_model=list[ColisResponse])
def list_colis_livreur(
    livreur_id: int,
    pagination: dict = Depends(pagination_params),
    service: ColisService = Depends(get_colis_service),
):
    return service.get_colis_by_livreur(livreur_id, pagination)


@router.get("/client/{client_id}", response_model=list[ColisResponse])
def list_colis_client(
    client_id: int,
    pagination: dict = Depends(pagination_params),
    service: ColisService = Depends(get_colis_service),
):
    return service.get_colis_by_client(client_id, pagination)


@router.get("/destinataire/{destinataire_id}", response_model=list[ColisResponse])
def list_colis_destinataire(
    destinataire_id: int,
    pagination: dict = Depends(pagination_params),
    service: ColisService = Depends(get_colis_service),
):
    return service.get_colis_by_destinataire(destinataire_id, pagination)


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
def update_colis(
    colis_id: int,
    payload: ColisUpdate,
    service: ColisService = Depends(get_colis_service),
):
    return service.update_colis(colis_id, payload)


@router.patch("/{colis_id}/statut", response_model=ColisResponse)
def update_colis_statut(
    colis_id: int,
    payload: ColisStatutUpdate,
    service: ColisService = Depends(get_colis_service),
):
    return service.update_statut(colis_id, payload)


@router.delete("/{colis_id}", status_code=204)
def delete_colis(colis_id: int, service: ColisService = Depends(get_colis_service)):
    service.delete_colis(colis_id)
