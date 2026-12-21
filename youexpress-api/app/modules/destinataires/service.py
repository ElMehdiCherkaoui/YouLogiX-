from sqlalchemy.orm import Session

from app.core.exceptions import BusinessRuleException, NotFoundException
from app.core.logging import logger
from app.modules.destinataires.mapper import to_destinataire_response
from app.modules.destinataires.models import Destinataire
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireResponse,
    DestinataireUpdate,
)


class DestinataireService:
    def __init__(self, db: Session):
        self.repo = DestinataireRepository(db)

    def _find_destinataire(self, destinataire_id: int) -> Destinataire:
        destinataire = self.repo.get_destinataire_by_id(destinataire_id)
        if not destinataire:
            raise NotFoundException(f"Destinataire {destinataire_id} introuvable.")
        return destinataire

    def get_all_destinataires(self, pagination: dict) -> list[DestinataireResponse]:
        destinataires = self.repo.get_all_destinataires(
            skip=pagination["skip"],
            limit=pagination["limit"],
            order_by=pagination["sort_by"],
            order_direction=pagination["order"],
        )
        return [to_destinataire_response(d) for d in destinataires]

    def get_destinataire(self, destinataire_id: int) -> DestinataireResponse:
        destinataire = self._find_destinataire(destinataire_id)
        return to_destinataire_response(destinataire)

    def create_destinataire(self, payload: DestinataireCreate) -> DestinataireResponse:
        if self.repo.get_destinataire_by_email(payload.email):
            raise BusinessRuleException(f"Le destinataire avec l'email '{payload.email}' existe déjà.")

        destinataire = Destinataire(**payload.model_dump())
        created = self.repo.create_destinataire(destinataire)
        logger.info(f"Destinataire créé: {created.nom} {created.prenom}")
        return to_destinataire_response(created)

    def update_destinataire(
        self, destinataire_id: int, payload: DestinataireUpdate
    ) -> DestinataireResponse:
        destinataire = self._find_destinataire(destinataire_id)
        data = payload.model_dump(exclude_unset=True)

        if "email" in data and data["email"] is not None:
            existing = self.repo.get_destinataire_by_email(data["email"])
            if existing and existing.id != destinataire.id:
                raise BusinessRuleException(
                    f"Le destinataire avec l'email '{data['email']}' existe déjà."
                )

        for field, value in data.items():
            setattr(destinataire, field, value)

        updated = self.repo.update_destinataire(destinataire)
        logger.info(f"Destinataire mis à jour: {updated.nom} {updated.prenom}")
        return to_destinataire_response(updated)

    def delete_destinataire(self, destinataire_id: int) -> None:
        destinataire = self._find_destinataire(destinataire_id)
        self.repo.delete_destinataire(destinataire)
        logger.info(f"Destinataire supprimé: id={destinataire_id}")