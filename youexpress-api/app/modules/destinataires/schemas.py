from pydantic import BaseModel, ConfigDict, EmailStr, Field


class DestinataireCreate(BaseModel):
    nom: str = Field(..., min_length=2, max_length=100, examples=["Tazi"])
    prenom: str = Field(..., min_length=2, max_length=100, examples=["Omar"])
    email: EmailStr = Field(..., max_length=100, examples=["omar.tazi@example.com"])
    telephone: str | None = Field(default=None, min_length=8, max_length=20, examples=["+212663334455"])
    adresse: str | None = Field(default=None, min_length=5, max_length=200, examples=["8 Boulevard Mohammed V"])
    ville: str | None = Field(default=None, max_length=100, examples=["Casablanca"])
    code_postal: str | None = Field(default=None, max_length=20, examples=["20100"])
    pays: str | None = Field(default=None, max_length=100, examples=["Maroc"])


class DestinataireUpdate(BaseModel):
    nom: str | None = Field(default=None, min_length=2, max_length=100)
    prenom: str | None = Field(default=None, min_length=2, max_length=100)
    email: EmailStr | None = Field(default=None, max_length=100)
    telephone: str | None = Field(default=None, min_length=8, max_length=20)
    adresse: str | None = Field(default=None, min_length=5, max_length=200)
    ville: str | None = Field(default=None, max_length=100)
    code_postal: str | None = Field(default=None, max_length=20)
    pays: str | None = Field(default=None, max_length=100)


class DestinataireResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nom: str
    prenom: str
    email: str
    telephone: str | None = None
    adresse: str | None = None
    ville: str | None = None
    code_postal: str | None = None
    pays: str | None = None