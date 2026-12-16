from app.modules.destinataires.models import Destinataire
from app.modules.destinataires.schemas import DestinataireResponse


def to_destinataire_response(destinataire: Destinataire) -> DestinataireResponse:
    return DestinataireResponse(
        id=destinataire.id,
        nom=destinataire.nom,
        prenom=destinataire.prenom,
        email=destinataire.email,
        telephone=destinataire.telephone,
        adresse=destinataire.adresse,
        ville=destinataire.ville,
        code_postal=destinataire.code_postal,
        pays=destinataire.pays,
    )