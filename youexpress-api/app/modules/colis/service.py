from typing import Optional

from sqlalchemy.orm import Session

from app.core.exceptions import BusinessRuleException, NotFoundException
from app.core.logging import logger
from app.modules.clients.models import Client
from app.modules.colis.mapper import to_colis_response, to_historique_response
from app.modules.colis.models import Colis, HistoriqueStatut
from app.modules.colis.repository import ColisRepository
from app.modules.colis.schemas import ColisCreate, ColisStatutUpdate, ColisUpdate
from app.modules.destinataires.models import Destinataire
from app.modules.livreurs.models import Livreur
from app.modules.zones.models import Zone


class ColisService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = ColisRepository(db)

    def _find_colis(self, colis_id: int):
        colis = self.repo.get_colis_by_id(colis_id)
        if not colis:
            raise NotFoundException(f"Colis {colis_id} introuvable.")
        return colis

    def _validate_relations(self,id_client: Optional[int] = None,id_destinataire: Optional[int] = None,id_zone: Optional[int] = None,id_livreur: Optional[int] = None,):
        if id_client is not None and not self.db.get(Client, id_client):
            raise NotFoundException(f"Client {id_client} introuvable.")
        if id_destinataire is not None and not self.db.get(Destinataire, id_destinataire):
            raise NotFoundException(f"Destinataire {id_destinataire} introuvable.")
        if id_zone is not None and not self.db.get(Zone, id_zone):
            raise NotFoundException(f"Zone {id_zone} introuvable.")
        if id_livreur is not None and not self.db.get(Livreur, id_livreur):
            raise NotFoundException(f"Livreur {id_livreur} introuvable.")

    def get_all_colis(self,pagination: dict,statut: Optional[str] = None,id_zone: Optional[int] = None,id_client: Optional[int] = None,id_livreur: Optional[int] = None,):
        colis_list = self.repo.get_all_colis(skip=pagination["skip"],limit=pagination["limit"],order_by=pagination["sort_by"],order_direction=pagination["order"],statut=statut,id_zone=id_zone,id_client=id_client,id_livreur=id_livreur,)
        return [to_colis_response(c) for c in colis_list]

    def get_colis(self, colis_id: int):
        colis = self._find_colis(colis_id)
        return to_colis_response(colis)

    def get_colis_historique(self, colis_id: int):
        colis = self._find_colis(colis_id)
        return [to_historique_response(h) for h in colis.historiques]

    def create_colis(self, payload: ColisCreate):
        self._validate_relations(id_client=payload.id_client,id_destinataire=payload.id_destinataire,id_zone=payload.id_zone,id_livreur=payload.id_livreur,)

        colis = Colis(**payload.model_dump())
        created = self.repo.create_colis(colis)

        historique = HistoriqueStatut(id_colis=created.id,ancien_statut=None,nouveau_statut=created.statut,id_livreur=created.id_livreur,)
        self.repo.add_historique(historique)
        self.db.refresh(created)

        logger.info(f"Colis créé: id={created.id}")
        return to_colis_response(created)

    def update_colis(self, colis_id: int, payload: ColisUpdate):
        colis = self._find_colis(colis_id)
        data = payload.model_dump(exclude_unset=True)

        self._validate_relations(
            id_zone=data.get("id_zone"),
            id_livreur=data.get("id_livreur"),
        )

        for field, value in data.items():
            setattr(colis, field, value)

        updated = self.repo.update_colis(colis)
        logger.info(f"Colis mis à jour: id={colis_id}")
        return to_colis_response(updated)

    def update_statut(self, colis_id: int, payload: ColisStatutUpdate):
        colis = self._find_colis(colis_id)

        if colis.statut == "livré":
            raise BusinessRuleException("Un colis déjà livré ne peut plus changer de statut.")
        if colis.statut == payload.nouveau_statut:
            raise BusinessRuleException(f"Le colis est déjà au statut '{colis.statut}'.")

        if payload.id_livreur is not None:
            self._validate_relations(id_livreur=payload.id_livreur)
            colis.id_livreur = payload.id_livreur

        ancien_statut = colis.statut
        colis.statut = payload.nouveau_statut
        updated = self.repo.update_colis(colis)

        historique = HistoriqueStatut(id_colis=colis.id,ancien_statut=ancien_statut,nouveau_statut=payload.nouveau_statut,id_livreur=colis.id_livreur,)
        self.repo.add_historique(historique)
        self.db.refresh(updated)

        logger.info(f"Statut colis {colis_id}: {ancien_statut} -> {payload.nouveau_statut}")
        return to_colis_response(updated)

    def delete_colis(self, colis_id: int) -> None:
        colis = self._find_colis(colis_id)
        self.repo.delete_colis(colis)
        logger.info(f"Colis supprimé: id={colis_id}")