from datetime import datetime, timedelta, timezone

from app.core.database import SessionLocal
from app.core.security import hash_password
from app.modules.auth.models import RoleEnum, Utilisateur
from app.modules.clients.models import Client
from app.modules.colis.models import Colis, HistoriqueStatut
from app.modules.destinataires.models import Destinataire
from app.modules.livreurs.models import Livreur
from app.modules.zones.models import Zone


def seed_database():
    db = SessionLocal()

    try:
        zone_casablanca = db.query(Zone).filter(Zone.nom == "Casablanca").first()
        if not zone_casablanca:
            zone_casablanca = Zone(nom="Casablanca", code_postal="20000")
            db.add(zone_casablanca)

        zone_rabat = db.query(Zone).filter(Zone.nom == "Rabat").first()
        if not zone_rabat:
            zone_rabat = Zone(nom="Rabat", code_postal="10000")
            db.add(zone_rabat)

        zone_safi = db.query(Zone).filter(Zone.nom == "Safi").first()
        if not zone_safi:
            zone_safi = Zone(nom="Safi", code_postal="46000")
            db.add(zone_safi)

        db.flush()

        client1 = db.query(Client).filter(Client.email == "client@youexpress.ma").first()
        if not client1:
            client1 = Client(
                nom="El Amrani",
                prenom="Youssef",
                email="client@youexpress.ma",
                telephone="+212600000001",
                adresse="12 Rue Zerktouni",
                ville="Casablanca",
                code_postal="20000",
                pays="Maroc",
            )
            db.add(client1)

        client2 = db.query(Client).filter(Client.email == "salma.bennis@youexpress.ma").first()
        if not client2:
            client2 = Client(
                nom="Bennis",
                prenom="Salma",
                email="salma.bennis@youexpress.ma",
                telephone="+212600000002",
                adresse="5 Avenue Hassan II",
                ville="Safi",
                code_postal="46000",
                pays="Maroc",
            )
            db.add(client2)

        destinataire1 = (
            db.query(Destinataire)
            .filter(Destinataire.email == "amina.tazi@youexpress.ma")
            .first()
        )
        if not destinataire1:
            destinataire1 = Destinataire(
                nom="Tazi",
                prenom="Amina",
                email="amina.tazi@youexpress.ma",
                telephone="+212600000003",
                adresse="8 Avenue Mohammed V",
                ville="Rabat",
                code_postal="10000",
                pays="Maroc",
            )
            db.add(destinataire1)

        destinataire2 = (
            db.query(Destinataire)
            .filter(Destinataire.email == "omar.alaoui@youexpress.ma")
            .first()
        )
        if not destinataire2:
            destinataire2 = Destinataire(
                nom="Alaoui",
                prenom="Omar",
                email="omar.alaoui@youexpress.ma",
                telephone="+212600000004",
                adresse="21 Rue de la Liberté",
                ville="Marrakech",
                code_postal="40000",
                pays="Maroc",
            )
            db.add(destinataire2)

        db.flush()

        livreur1 = db.query(Livreur).filter(Livreur.phone_number == "+212600000005").first()
        if not livreur1:
            livreur1 = Livreur(
                name="Yassine",
                prenom="Ait Lahcen",
                phone_number="+212600000005",
                vehicule="Moto",
                id_zone=zone_casablanca.id,
            )
            db.add(livreur1)

        livreur2 = db.query(Livreur).filter(Livreur.phone_number == "+212600000006").first()
        if not livreur2:
            livreur2 = Livreur(
                name="Hamza",
                prenom="El Fassi",
                phone_number="+212600000006",
                vehicule="Fourgon",
                id_zone=zone_rabat.id,
            )
            db.add(livreur2)

        db.flush()

        admin = db.query(Utilisateur).filter(
            Utilisateur.email == "admin@youexpress.ma"
        ).first()
        if not admin:
            admin = Utilisateur(
                email="admin@youexpress.ma",
                mot_de_passe_hash=hash_password("password123"),
                role=RoleEnum.GESTIONNAIRE,
                actif=True,
            )
            db.add(admin)

        courier_user = db.query(Utilisateur).filter(
            Utilisateur.email == "livreur@youexpress.ma"
        ).first()
        if not courier_user:
            courier_user = Utilisateur(
                email="livreur@youexpress.ma",
                mot_de_passe_hash=hash_password("password123"),
                role=RoleEnum.LIVREUR,
                actif=True,
                livreur_id=livreur1.id,
            )
            db.add(courier_user)

        client_user = db.query(Utilisateur).filter(
            Utilisateur.email == "client@youexpress.ma"
        ).first()
        if not client_user:
            client_user = Utilisateur(
                email="client@youexpress.ma",
                mot_de_passe_hash=hash_password("password123"),
                role=RoleEnum.CLIENT_EXPEDITEUR,
                actif=True,
                client_id=client1.id,
            )
            db.add(client_user)

        db.flush()

        colis1 = db.get(Colis, 1)
        if not colis1:
            colis1 = Colis(
                id=1,
                description="Documents importants",
                poids=0.5,
                statut="en transit",
                ville_destination="Rabat",
                priorite="haute",
                id_client=client1.id,
                id_destinataire=destinataire1.id,
                id_zone=zone_rabat.id,
                id_livreur=livreur1.id,
            )
            db.add(colis1)
            db.flush()

        history1 = (
            db.query(HistoriqueStatut)
            .filter(HistoriqueStatut.id_colis == colis1.id)
            .order_by(HistoriqueStatut.timestamp)
            .all()
        )
        now = datetime.now(timezone.utc)
        if len(history1) == 0:
            db.add(
                HistoriqueStatut(
                    id_colis=colis1.id,
                    ancien_statut=None,
                    nouveau_statut="créé",
                    timestamp=now - timedelta(days=2),
                    id_livreur=livreur1.id,
                )
            )
        if len(history1) < 2:
            db.add(
                HistoriqueStatut(
                    id_colis=colis1.id,
                    ancien_statut="collecté",
                    nouveau_statut="en transit",
                    timestamp=now - timedelta(days=1),
                    id_livreur=livreur1.id,
                )
            )

        colis2 = db.get(Colis, 2)
        if not colis2:
            colis2 = Colis(
                id=2,
                description="Coffret artisanal de Safi",
                poids=1.2,
                statut="créé",
                ville_destination="Casablanca",
                priorite="normale",
                id_client=client2.id,
                id_destinataire=destinataire2.id,
                id_zone=zone_casablanca.id,
                id_livreur=livreur2.id,
            )
            db.add(colis2)
            db.flush()
            db.add(
                HistoriqueStatut(
                    id_colis=colis2.id,
                    ancien_statut=None,
                    nouveau_statut=colis2.statut,
                    id_livreur=colis2.id_livreur,
                )
            )

        colis3 = db.get(Colis, 3)
        if not colis3:
            colis3 = Colis(
                id=3,
                description="Petit colis de vêtements",
                poids=2.0,
                statut="créé",
                ville_destination="Marrakech",
                priorite="basse",
                id_client=client1.id,
                id_destinataire=destinataire2.id,
                id_zone=zone_safi.id,
                id_livreur=livreur1.id,
            )
            db.add(colis3)
            db.flush()
            db.add(
                HistoriqueStatut(
                    id_colis=colis3.id,
                    ancien_statut=None,
                    nouveau_statut=colis3.statut,
                    id_livreur=colis3.id_livreur,
                )
            )

        db.commit()
        print("Seed data inserted successfully.")
        print("Test login credentials:")
        print("  Manager: admin@youexpress.ma / password123")
        print("  Courier: livreur@youexpress.ma / password123")
        print("  Client:  client@youexpress.ma / password123")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
