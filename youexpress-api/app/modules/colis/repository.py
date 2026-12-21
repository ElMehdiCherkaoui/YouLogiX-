from typing import Optional

from sqlalchemy import asc, desc, select
from sqlalchemy.orm import Session

from app.modules.colis.models import Colis, HistoriqueStatut


class ColisRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all_colis(
        self,
        skip: int = 0,
        limit: int = 10,
        order_by: str = "id",
        order_direction: str = "asc",
        statut: Optional[str] = None,
        id_zone: Optional[int] = None,
        id_client: Optional[int] = None,
        id_destinataire: Optional[int] = None,
        id_livreur: Optional[int] = None,
        ville_destination: Optional[str] = None,
        priorite: Optional[str] = None,
    ):
        order_column = getattr(Colis, order_by, None)
        if not order_column:
            raise ValueError(f"Invalid order_by column: {order_by}")

        query = select(Colis)

        if statut:
            query = query.where(Colis.statut == statut)
        if id_zone:
            query = query.where(Colis.id_zone == id_zone)
        if id_client:
            query = query.where(Colis.id_client == id_client)
        if id_destinataire:
            query = query.where(Colis.id_destinataire == id_destinataire)
        if id_livreur:
            query = query.where(Colis.id_livreur == id_livreur)
        if ville_destination:
            query = query.where(Colis.ville_destination.ilike(f"%{ville_destination}%"))
        if priorite:
            query = query.where(Colis.priorite == priorite)

        order_func = asc if order_direction == "asc" else desc
        query = query.order_by(order_func(order_column)).offset(skip).limit(limit)
        return list(self.db.execute(query).scalars().all())

    def get_colis_by_id(self, colis_id: int):
        return self.db.get(Colis, colis_id)

    def get_livreur_tour(self, livreur_id: int, skip: int = 0, limit: int = 10):
        query = (
            select(Colis)
            .where(Colis.id_livreur == livreur_id)
            .order_by(asc(Colis.id_zone), asc(Colis.ville_destination), asc(Colis.id))
            .offset(skip)
            .limit(limit)
        )
        return list(self.db.execute(query).scalars().all())

    def create_colis(self, colis: Colis):
        self.db.add(colis)
        self.db.commit()
        self.db.refresh(colis)
        return colis

    def update_colis(self, colis: Colis):
        self.db.commit()
        self.db.refresh(colis)
        return colis

    def delete_colis(self, colis: Colis):
        self.db.delete(colis)
        self.db.commit()

    def add_historique(self, historique: HistoriqueStatut):
        self.db.add(historique)
        self.db.commit()
        self.db.refresh(historique)
        return historique
