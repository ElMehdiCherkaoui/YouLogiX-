from app.modules.colis.models import Colis, HistoriqueStatut
from app.modules.colis.schemas import ColisResponse, HistoriqueStatutResponse


def to_historique_response(historique: HistoriqueStatut):
    return HistoriqueStatutResponse(
        id=historique.id,
        ancien_statut=historique.ancien_statut,
        nouveau_statut=historique.nouveau_statut,
        timestamp=historique.timestamp,
        id_livreur=historique.id_livreur,
    )


def to_colis_response(colis: Colis):
    return ColisResponse(
        id=colis.id,
        description=colis.description,
        poids=colis.poids,
        statut=colis.statut,
        ville_destination=colis.ville_destination,
        priorite=colis.priorite,
        id_client=colis.id_client,
        id_destinataire=colis.id_destinataire,
        id_zone=colis.id_zone,
        id_livreur=colis.id_livreur,
        created_at=colis.created_at,
        historiques=[to_historique_response(h) for h in colis.historiques],
    )