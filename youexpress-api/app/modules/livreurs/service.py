from sqlalchemy.orm import Session

from app.core.exceptions import BusinessRuleException, NotFoundException
from app.core.logging import logger
from app.modules.livreurs.mapper import to_livreur_response
from app.modules.livreurs.models import Livreur
from app.modules.livreurs.repository import LivreurRepository
from app.modules.livreurs.schemas import LivreurCreate, LivreurUpdate
from app.modules.zones.repository import ZoneRepository


class LivreurService:
    def __init__(self, db: Session):
        self.repo = LivreurRepository(db)
        self.zone_repo = ZoneRepository(db)

    def _find_livreur(self, livreur_id: int):
        livreur = self.repo.get_livreur_by_id(livreur_id)
        if not livreur:
            raise NotFoundException(f"Livreur {livreur_id} introuvable.")
        return livreur

    def get_all_livreurs(self, pagination: dict):
        livreurs = self.repo.get_all_livreurs(
            skip=pagination["skip"],
            limit=pagination["limit"],
            order_by=pagination["sort_by"],
            order_direction=pagination["order"],
        )
        return [to_livreur_response(l) for l in livreurs]

    def get_livreur(self, livreur_id: int):
        livreur = self._find_livreur(livreur_id)
        return to_livreur_response(livreur)

    def create_livreur(self, payload: LivreurCreate):
        if self.repo.get_livreur_by_phone_number(payload.phone_number):
            raise BusinessRuleException("Ce numéro de téléphone existe déjà.")

        if not self.zone_repo.get_zone_by_id(payload.id_zone):
            raise NotFoundException(f"Zone {payload.id_zone} introuvable.")

        livreur = Livreur(**payload.model_dump())
        created = self.repo.create_livreur(livreur)
        logger.info(f"Livreur créé: {created.name} {created.prenom}")
        return to_livreur_response(created)

    def update_livreur(self, livreur_id: int, payload: LivreurUpdate):
        livreur = self._find_livreur(livreur_id)
        data = payload.model_dump(exclude_unset=True)

        if "id_zone" in data and not self.zone_repo.get_zone_by_id(data["id_zone"]):
            raise NotFoundException(f"Zone {data['id_zone']} introuvable.")

        for field, value in data.items():
            setattr(livreur, field, value)

        updated = self.repo.update_livreur(livreur)
        logger.info(f"Livreur mis à jour: {updated.name} {updated.prenom}")
        return to_livreur_response(updated)

    def delete_livreur(self, livreur_id: int):
        livreur = self._find_livreur(livreur_id)
        self.repo.delete_livreur(livreur)
        logger.info(f"Livreur supprimé: id={livreur_id}")