from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field

StatutType = Literal["créé", "collecté", "en stock", "en transit", "livré"]


class ColisCreate(BaseModel):
    description: str = Field(..., min_length=2, max_length=255, examples=["Carton électronique"])
    poids: float = Field(..., gt=0, examples=[2.5])
    id_client: int = Field(..., examples=[1])
    id_destinataire: int = Field(..., examples=[1])
    id_zone: int = Field(..., examples=[1])
    id_livreur: Optional[int] = Field(None, examples=[1])


class ColisUpdate(BaseModel):
    description: Optional[str] = Field(None, min_length=2, max_length=255)
    poids: Optional[float] = Field(None, gt=0)
    id_zone: Optional[int] = None
    id_livreur: Optional[int] = None


class ColisStatutUpdate(BaseModel):
    nouveau_statut: StatutType = Field(..., examples=["en transit"])
    id_livreur: Optional[int] = Field(None, examples=[1])


class HistoriqueStatutResponse(BaseModel):
    id: int
    ancien_statut: Optional[str] = None
    nouveau_statut: str
    timestamp: datetime
    id_livreur: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)


class ColisResponse(BaseModel):
    id: int
    description: str
    poids: float
    statut: str
    id_client: int
    id_destinataire: int
    id_zone: int
    id_livreur: Optional[int] = None
    created_at: datetime
    historiques: list[HistoriqueStatutResponse] = []

    model_config = ConfigDict(from_attributes=True)