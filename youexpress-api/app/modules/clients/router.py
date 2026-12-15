from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.dependencies import pagination_params
from app.modules.clients.schemas import ClientCreate, ClientResponse, ClientUpdate
from app.modules.clients.service import ClientService

router = APIRouter(prefix="/clients", tags=["Clients"])

def get_client_service(db: Session = Depends(get_db)):
    return ClientService(db)

@router.get("/", response_model=list[ClientResponse])
def list_clients(pagination: dict = Depends(pagination_params), service: ClientService = Depends(get_client_service)):
    return service.get_all_clients(pagination)

@router.get("/{client_id}", response_model=ClientResponse)
def get_client(client_id: int, service: ClientService = Depends(get_client_service)):
    return service.get_client(client_id)

@router.post("/", response_model=ClientResponse)
def create_client(payload: ClientCreate, service: ClientService = Depends(get_client_service)):
    return service.create_client(payload)

@router.patch("/{client_id}", response_model=ClientResponse)
def update_client(client_id: int, payload: ClientUpdate, service: ClientService = Depends(get_client_service)):
    return service.update_client(client_id, payload)

@router.delete("/{client_id}", status_code=204)
def delete_client(client_id: int, service: ClientService = Depends(get_client_service)):
    return service.delete_client(client_id)