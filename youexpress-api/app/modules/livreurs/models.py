from sqlalchemy import Column, ForeignKey, Integer, String

from app.core.database import Base


class Livreur(Base):
    __tablename__ = "livreurs"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    prenom = Column(String, nullable=False)
    phone_number = Column(String, unique=True, nullable=False)
    vehicule = Column(String, nullable=False)
    id_zone = Column(Integer, ForeignKey("zones.id"), nullable=False)