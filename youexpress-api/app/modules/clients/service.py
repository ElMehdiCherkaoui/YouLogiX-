from sqlalchemy.orm import Session

from app.core.exceptions import BusinessRuleException, NotFoundException
from app.core.logging import logger
from app.modules.clients.mapper import to_client_response
from app.modules.clients.models import Client
from app.modules.clients.repository import ClientRepository
from app.modules.clients.schemas import ClientCreate, ClientResponse, ClientUpdate

class ClientService:
    def __init__(self, db: Session):
        self.repo = ClientRepository(db)

    def _find_client(self, client_id: int) -> Client:
        client = self.repo.get_client_by_id(client_id)
        if not client:
            raise NotFoundException(f"Client {client_id} introuvable.")
        return client

    def get_all_clients(self, pagination: dict) -> list[ClientResponse]:
        clients = self.repo.get_all_clients(
            skip=pagination["skip"],
            limit=pagination["limit"],
            order_by=pagination["sort_by"],
            order_direction=pagination["order"],
        )
        return [to_client_response(c) for c in clients]

    def get_client(self, client_id: int) -> ClientResponse:
        client = self._find_client(client_id)
        return to_client_response(client)

    def create_client(self, payload: ClientCreate) -> ClientResponse:
        if self.repo.get_client_by_email(payload.email):
            raise BusinessRuleException(f"Le client avec l'email '{payload.email}' existe déjà.")

        client = Client(**payload.model_dump())
        created = self.repo.create_client(client)
        logger.info(f"Client créé: {created.nom} {created.prenom}")
        return to_client_response(created)

    def update_client(self, client_id: int, payload: ClientUpdate) -> ClientResponse:
        client = self._find_client(client_id)
        data = payload.model_dump(exclude_unset=True)

        if "email" in data and data["email"] is not None:
            existing_client = self.repo.get_client_by_email(data["email"])
            if existing_client and existing_client.id != client.id:
                raise BusinessRuleException(f"Le client avec l'email '{data['email']}' existe déjà.")

        for field, value in data.items():
            setattr(client, field, value)

        updated = self.repo.update_client(client)
        logger.info(f"Client mis à jour: {updated.nom} {updated.prenom}")
        return to_client_response(updated)

    def delete_client(self, client_id: int) -> None:
        client = self._find_client(client_id)
        self.repo.delete_client(client)
        logger.info(f"Client supprimé: id={client_id}")