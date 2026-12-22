from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.security import create_access_token, hash_password, verify_password
from app.modules.auth.models import RoleEnum, Utilisateur
from app.modules.auth.repository import AuthRepository
from app.modules.auth.schemas import LoginRequest, RegisterRequest, TokenResponse
from app.modules.clients.models import Client


class AuthService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = AuthRepository(db)

    def register(self, data: RegisterRequest):
        if self.repo.get_by_email(data.email):
            raise HTTPException(status_code=400, detail="Email already registered")

        client = self.db.query(Client).filter(Client.email == data.email).first()
        if not client:
            client = Client(
                nom=data.nom,
                prenom=data.prenom,
                email=data.email,
                telephone=data.telephone,
                adresse=data.adresse,
                ville=data.ville,
                code_postal=data.code_postal,
                pays=data.pays,
            )
            self.db.add(client)
            self.db.flush()

        user = Utilisateur(
            email=data.email,
            mot_de_passe_hash=hash_password(data.password),
            role=RoleEnum.CLIENT_EXPEDITEUR,
            actif=True,
            client_id=client.id,
        )
        return self.repo.create(user)

    def login(self, data: LoginRequest):
        user = self.repo.get_by_email(data.email)
        if not user or not verify_password(data.password, user.mot_de_passe_hash):
            raise HTTPException(status_code=401, detail="Invalid email or password")
        if not user.actif:
            raise HTTPException(status_code=401, detail="Inactive account")

        token = create_access_token(user_id=user.id, role=user.role.value)
        return TokenResponse(access_token=token)