from pydantic import BaseModel, Field

class ClientCreate(BaseModel):
    nom: str = Field(..., min_length=2, max_length=100, examples=["John Doe"])
    prenom: str = Field(..., min_length=2, max_length=100, examples=["John"])
    email: str = Field(..., min_length=5, max_length=100, examples=["john.doe@example.com"])
    telephone: str = Field(None, min_length=10, max_length=20, examples=["+33 1 23 45 67 89"])
    adresse: str = Field(None, min_length=5, max_length=200, examples=["123 Main St, City, Country"])

class ClientUpdate(BaseModel):
    nom: str | None = Field(default=None, min_length=2, max_length=100)
    prenom: str | None = Field(default=None, min_length=2, max_length=100)
    email: str | None = Field(default=None, min_length=5, max_length=100)
    telephone: str | None = Field(default=None, min_length=10, max_length=20)
    adresse: str | None = Field(default=None, min_length=5, max_length=200)

class ClientResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    email: str
    telephone: str | None
    adresse: str | None