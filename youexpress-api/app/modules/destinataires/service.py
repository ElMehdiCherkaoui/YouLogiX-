from sqlalchemy.orm import Session

from app.core.exceptions import BusinessRuleException, NotFoundException
from app.core.logging import logger
from app.modules.destinataires.mapper import to_destinataire_response
from app.modules.destinataires.models import Destinataire
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.destinataires.schemas import DestinataireCreate, DestinataireResponse, DestinataireUpdate

class DestinataireService:
    def __init__(self, db: Session):
        self.repo = DestinataireRepository(db)

    def _find_destinataire(self, destinataire_id: int):
        destinataire = self.repo.get_destinataire_by_id(destinataire_id)
        if not destinataire:
            raise NotFoundException(f"Destinataire {destinataire_id} introuvable.")
        return destinataire

    def get_all_destinataires(self, pagination: dict):
        destinataires = self.repo.get_all_destinataires(
            skip=pagination["skip"],
            limit=pagination["limit"],
            order_by=pagination["sort_by"],
            order_direction=pagination["order"],
        )
        return [to_destinataire_response(d) for d in destinataires]

    def get_destinataire(self, destinataire_id: int):
        destinataire = self._find_destinataire(destinataire_id)
        return to_destinataire_response(destinataire)
    
    def create_destinataire(self, payload: DestinataireCreate):
        if self.repo.get_destinataire_by_email(payload.email):
            raise BusinessRuleException(f"Le destinataire avec l'email '{payload.email}' existe déjà.")

        destinataire = Destinataire(
            nom=payload.nom,
            prenom=payload.prenom,
            email=payload.email,
            numero_telephone=payload.numero_telephone,
            adresse=payload.adresse
        )
        created = self.repo.create_destinataire(destinataire)
        logger.info(f"Destinataire créé: {created.nom} {created.prenom}")
        return to_destinataire_response(created)

    
    def delete_destinataire(self, destinataire_id: int):
        destinataire = self._find_destinataire(destinataire_id)
        self.repo.delete_destinataire(destinataire)
        logger.info(f"Destinataire supprimé: {destinataire.nom} {destinataire.prenom}")

    def update_destinataire(self, destinataire_id: int, payload: DestinataireUpdate):
        destinataire = self._find_destinataire(destinataire_id) 
        for field, value in payload.dict(exclude_unset=True).items():
            setattr(destinataire, field, value)
        updated = self.repo.update_destinataire(destinataire)
        logger.info(f"Destinataire mis à jour: {updated.nom} {updated.prenom}")
        return to_destinataire_response(updated)

