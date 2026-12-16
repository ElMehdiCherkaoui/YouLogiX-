from fastapi import APIRouter, Depends,status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import pagination_params
from app.modules.destinataires.schemas import DestinataireCreate, DestinataireResponse, DestinataireUpdate
from app.modules.destinataires.service import DestinataireService

router = APIRouter(prefix="/destinataires", tags=["Destinataires"])

def get_destinataire_service(db: Session = Depends(get_db)):
    return DestinataireService(db)

@router.get("/", response_model=list[DestinataireResponse])
def list_destinataires(pagination: dict = Depends(pagination_params), service: DestinataireService = Depends(get_destinataire_service)):
    return service.get_all_destinataires(pagination)

@router.get("/{destinataire_id}", response_model=DestinataireResponse)
def get_destinataire(destinataire_id: int, service: DestinataireService = Depends(get_destinataire_service)):
    return service.get_destinataire(destinataire_id)

@router.post("/", response_model=DestinataireResponse, status_code=status.HTTP_201_CREATED)
def create_destinataire(payload: DestinataireCreate, service: DestinataireService = Depends(get_destinataire_service)):
    return service.create_destinataire(payload)

@router.patch("/{destinataire_id}", response_model=DestinataireResponse)
def update_destinataire(destinataire_id: int, payload: DestinataireUpdate, service: DestinataireService = Depends(get_destinataire_service)):
    return service.update_destinataire(destinataire_id, payload)

@router.delete("/{destinataire_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_destinataire(destinataire_id: int, service: DestinataireService = Depends(get_destinataire_service)):
    service.delete_destinataire(destinataire_id)

