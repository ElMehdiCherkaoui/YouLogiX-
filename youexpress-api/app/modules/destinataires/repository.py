from sqlalchemy import asc, desc, select
from sqlalchemy.orm import Session

from app.modules.destinataires.models import Destinataire

class DestinataireRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all_destinataires(self, skip: int = 0, limit: int = 10, order_by: str = "id", order_direction: str = "asc"):
        order_column = getattr(Destinataire, order_by, None)
        if not order_column:
            raise ValueError(f"Invalid order_by column: {order_by}")

        order_func = asc if order_direction == "asc" else desc
        query = select(Destinataire).order_by(order_func(order_column)).offset(skip).limit(limit)
        return self.db.execute(query).scalars().all()

    def get_destinataire_by_id(self, destinataire_id: int):
        return self.db.get(Destinataire, destinataire_id)

    def get_destinataire_by_email(self, email: str):
        query = select(Destinataire).where(Destinataire.email == email)
        return self.db.execute(query).scalars().first()

    def create_destinataire(self, destinataire: Destinataire):
        self.db.add(destinataire)
        self.db.commit()
        self.db.refresh(destinataire)
        return destinataire

    def update_destinataire(self, destinataire: Destinataire):
        self.db.commit()
        self.db.refresh(destinataire)
        return destinataire

    def delete_destinataire(self, destinataire: Destinataire):
        self.db.delete(destinataire)
        self.db.commit()
        self.db.refresh(destinataire)
        return destinataire