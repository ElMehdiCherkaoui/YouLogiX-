from sqlalchemy import asc, desc, select
from sqlalchemy.orm import Session

from app.modules.zones.models import Zone


class ZoneRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all_zones(self, skip: int = 0, limit: int = 10, order_by: str = "id", order_direction: str = "asc"):
        order_column = getattr(Zone, order_by, None)
        if not order_column:
            raise ValueError(f"Invalid order_by column: {order_by}")

        order_func = asc if order_direction == "asc" else desc
        query = select(Zone).order_by(order_func(order_column)).offset(skip).limit(limit)
        return self.db.execute(query).scalars().all()

    def get_zone_by_id(self, zone_id: int):
        return self.db.get(Zone, zone_id)

    def get_zone_by_nom(self, nom: str):
        query = select(Zone).where(Zone.nom == nom)
        return self.db.execute(query).scalars().first()

    def create_zone(self, zone: Zone):
        self.db.add(zone)
        self.db.commit()
        self.db.refresh(zone)
        return zone

    def update_zone(self, zone: Zone):
        self.db.commit()
        self.db.refresh(zone)
        return zone

    def delete_zone(self, zone: Zone):
        self.db.delete(zone)
        self.db.commit()