from pydantic import BaseModel, Field

class DestinataireCreate(BaseModel):
    nom: str = Field(..., min_length=2, max_length=100, examples=["John Doe"])
    prenom: str = Field(..., min_length=2, max_length=100, examples=["John"])
    email: str = Field(..., min_length=5, max_length=100, examples=["john.doe@example.com"])
    numero_telephone: str = Field(..., min_length=10, max_length=15, examples=["+212600000000"])
    adresse: str = Field(..., min_length=5, max_length=200, examples=["123 Main St, Casablanca"])

class DestinataireUpdate(BaseModel):
    nom: str = Field(None, min_length=2, max_length=100, examples=["John Doe"])
    prenom: str = Field(None, min_length=2, max_length=100, examples=["John"])
    email: str = Field(None, min_length=5, max_length=100, examples=["john.doe@example.com"])
    numero_telephone: str = Field(None, min_length=10, max_length=15, examples=["+212600000000"])
    adresse: str = Field(None, min_length=5, max_length=200, examples=["123 Main St, Casablanca"])

class DestinataireResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    email: str
    numero_telephone: str
    adresse: str
