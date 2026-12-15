from sqlalchemy.orm import Session

from app.core.exceptions import BusinessRuleException, NotFoundException
from app.core.logging import logger
from app.modules.zones.mapper import to_zone_response
from app.modules.zones.models import Zone
from app.modules.zones.repository import ZoneRepository
from app.modules.zones.schemas import ZoneCreate, ZoneResponse, ZoneUpdate


class ZoneService:
    def __init__(self, db: Session):
        self.repo = ZoneRepository(db)

    def _find_zone(self, zone_id: int):
        zone = self.repo.get_zone_by_id(zone_id)
        if not zone:
            raise NotFoundException(f"Zone {zone_id} introuvable.")
        return zone

    def get_all_zones(self, pagination: dict):
        zones = self.repo.get_all_zones(
            skip=pagination["skip"],
            limit=pagination["limit"],
            order_by=pagination["sort_by"],
            order_direction=pagination["order"],
        )
        return [to_zone_response(z) for z in zones]

    def get_zone(self, zone_id: int):
        zone = self._find_zone(zone_id)
        return to_zone_response(zone)

    def create_zone(self, payload: ZoneCreate):
        if self.repo.get_zone_by_nom(payload.nom):
            raise BusinessRuleException(f"La zone '{payload.nom}' existe déjà.")

        zone = Zone(nom=payload.nom, code_postal=payload.code_postal)
        created = self.repo.create_zone(zone)
        logger.info(f"Zone créée: {created.nom}")
        return to_zone_response(created)

    def update_zone(self, zone_id: int, payload: ZoneUpdate):
        zone = self._find_zone(zone_id)

        if payload.nom is not None:
            zone.nom = payload.nom
        if payload.code_postal is not None:
            zone.code_postal = payload.code_postal

        updated = self.repo.update_zone(zone)
        return to_zone_response(updated)

    def delete_zone(self, zone_id: int) -> None:
        zone = self._find_zone(zone_id)
        self.repo.delete_zone(zone)
        logger.info(f"Zone supprimée: id={zone_id}")