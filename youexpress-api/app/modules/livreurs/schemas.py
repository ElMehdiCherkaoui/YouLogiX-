from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class LivreurBase(BaseModel):
    name: str = Field(..., examples=["John"])
    prenom: str = Field(..., examples=["Doe"])
    phone_number: str = Field(..., examples=["+212600000000"])
    vehicule: str = Field(..., examples=["Moto"])
    id_zone: int = Field(..., examples=[1])


class LivreurCreate(LivreurBase):
    pass


class LivreurResponse(LivreurBase):
    id: int = Field(..., examples=[1])

    model_config = ConfigDict(from_attributes=True)


class LivreurUpdate(BaseModel):
    name: Optional[str] = Field(None, examples=["John"])
    prenom: Optional[str] = Field(None, examples=["Doe"])
    phone_number: Optional[str] = Field(None, examples=["+212600000000"])
    vehicule: Optional[str] = Field(None, examples=["Moto"])
    id_zone: Optional[int] = Field(None, examples=[1])