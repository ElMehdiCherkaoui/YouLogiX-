from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.modules.auth.models import RoleEnum


class RegisterRequest(BaseModel):
    nom: str = Field(..., min_length=2, max_length=100)
    prenom: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=6)
    telephone: str | None = None
    adresse: str | None = None
    ville: str | None = None
    code_postal: str | None = None
    pays: str | None = None


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: RoleEnum
    actif: bool
    created_at: datetime
    client_id: int | None = None
    livreur_id: int | None = None

    model_config = ConfigDict(from_attributes=True)