from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Destinataire(Base):
    __tablename__ = "destinataires"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    nom: Mapped[str] = mapped_column(String(100), nullable=False)
    prenom: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    telephone: Mapped[str] = mapped_column(String(20), nullable=True)
    adresse: Mapped[str] = mapped_column(String(200), nullable=True)
    ville: Mapped[str] = mapped_column(String(100), nullable=True)
    code_postal: Mapped[str] = mapped_column(String(20), nullable=True)
    pays: Mapped[str] = mapped_column(String(100), nullable=True)