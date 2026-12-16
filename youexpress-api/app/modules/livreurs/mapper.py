from app.modules.livreurs.models import Livreur
from app.modules.livreurs.schemas import LivreurResponse



def to_livreur_response(livreur: Livreur):
    return LivreurResponse(
        id=livreur.id,
        nom=livreur.nom,
        prenom=livreur.prenom,
        telephone=livreur.telephone,
        vehicule=livreur.vehicule,
        id_zone=livreur.id_zone,
    )