from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import pagination_params
from app.modules.livreurs.schemas import LivreurCreate, LivreurResponse, LivreurUpdate
from app.modules.livreurs.service import LivreurService

router = APIRouter(prefix="/livreurs", tags=["Livreurs"])


def get_livreur_service(db: Session = Depends(get_db)):
    return LivreurService(db)


@router.get("/", response_model=list[LivreurResponse])
def list_livreurs(
    pagination: dict = Depends(pagination_params),
    service: LivreurService = Depends(get_livreur_service),
):
    return service.get_all_livreurs(pagination)


@router.get("/{livreur_id}", response_model=LivreurResponse)
def get_livreur(livreur_id: int, service: LivreurService = Depends(get_livreur_service)):
    return service.get_livreur(livreur_id)


@router.post("/", response_model=LivreurResponse, status_code=201)
def create_livreur(payload: LivreurCreate, service: LivreurService = Depends(get_livreur_service)):
    return service.create_livreur(payload)


@router.patch("/{livreur_id}", response_model=LivreurResponse)
def update_livreur(
    livreur_id: int,
    payload: LivreurUpdate,
    service: LivreurService = Depends(get_livreur_service),
):
    return service.update_livreur(livreur_id, payload)


@router.delete("/{livreur_id}", status_code=204)
def delete_livreur(livreur_id: int, service: LivreurService = Depends(get_livreur_service)):
    return service.delete_livreur(livreur_id)