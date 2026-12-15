from sqlalchemy import asc, desc, select
from sqlalchemy.orm import Session
from app.modules.clients.models import Client


class ClientRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all_clients(self, skip: int = 0, limit: int = 10, order_by: str = "id", order_direction: str = "asc"):
        order_column = getattr(Client, order_by, None)
        if not order_column:
            raise ValueError(f"Invalid order_by column: {order_by}")

        order_func = asc if order_direction == "asc" else desc
        query = select(Client).order_by(order_func(order_column)).offset(skip).limit(limit)
        return self.session.execute(query).scalars().all()
    def get_client_by_id(self, client_id: int):
        return self.session.get(Client, client_id)
    def get_client_by_email(self, email: str):
        query = select(Client).where(Client.email == email)
        return self.session.execute(query).scalars().first()
    def create_client(self, client: Client):
        self.session.add(client)
        self.session.commit()
        self.session.refresh(client)
        return client
    def update_client(self, client: Client):
        self.session.commit()
        self.session.refresh(client)
        return client
    def delete_client(self, client: Client):
        self.session.delete(client)
        self.session.commit()
        return 'Client deleted successfully data : ' + str(client)

    