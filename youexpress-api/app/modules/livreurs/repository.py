from sqlalchemy import asc, desc, select
from sqlalchemy.orm import Session

from app.modules.livreurs.models import Livreur


class LivreurRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all_livreurs(
        self,
        skip: int = 0,
        limit: int = 10,
        order_by: str = "id",
        order_direction: str = "asc",
    ):
        order_column = getattr(Livreur, order_by, None)
        if not order_column:
            raise ValueError(f"Invalid order_by column: {order_by}")

        order_func = asc if order_direction == "asc" else desc
        query = select(Livreur).order_by(order_func(order_column)).offset(skip).limit(limit)
        return self.db.execute(query).scalars().all()

    def get_livreur_by_id(self, livreur_id: int):
        return self.db.get(Livreur, livreur_id)

    def get_livreur_by_phone_number(self, phone_number: str):
        query = select(Livreur).where(Livreur.phone_number == phone_number)
        return self.db.execute(query).scalars().first()

    def create_livreur(self, livreur: Livreur):
        self.db.add(livreur)
        self.db.commit()
        self.db.refresh(livreur)
        return livreur

    def update_livreur(self, livreur: Livreur):
        self.db.commit()
        self.db.refresh(livreur)
        return livreur

    def delete_livreur(self, livreur: Livreur) -> None:
        self.db.delete(livreur)
        self.db.commit()