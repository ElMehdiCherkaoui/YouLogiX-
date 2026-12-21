from datetime import datetime, timezone

from sqlalchemy import Column, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class Colis(Base):
    __tablename__ = "colis"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(String(255), nullable=False)
    poids = Column(Float, nullable=False)
    statut = Column(String(50), nullable=False, default="créé")
    ville_destination = Column(String(100), nullable=False, server_default="Casablanca")
    priorite = Column(String(20), nullable=False, default="normale", server_default="normale")

    id_client = Column(Integer, ForeignKey("clients.id"), nullable=False)
    id_destinataire = Column(Integer, ForeignKey("destinataires.id"), nullable=False)
    id_zone = Column(Integer, ForeignKey("zones.id"), nullable=False)
    id_livreur = Column(Integer, ForeignKey("livreurs.id"), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    historiques = relationship(
        "HistoriqueStatut",
        back_populates="colis",
        cascade="all, delete-orphan",
        order_by="HistoriqueStatut.timestamp",
    )


class HistoriqueStatut(Base):
    __tablename__ = "historique_statuts"

    id = Column(Integer, primary_key=True, index=True)
    id_colis = Column(Integer, ForeignKey("colis.id", ondelete="CASCADE"), nullable=False)
    ancien_statut = Column(String(50), nullable=True)
    nouveau_statut = Column(String(50), nullable=False)
    timestamp = Column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )
    id_livreur = Column(Integer, ForeignKey("livreurs.id"), nullable=True)

    colis = relationship("Colis", back_populates="historiques")