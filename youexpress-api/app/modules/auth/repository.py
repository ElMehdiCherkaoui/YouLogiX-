from sqlalchemy.orm import Session
from app.modules.auth.models import Utilisateur


class AuthRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_email(self, email: str):
        return self.db.query(Utilisateur).filter(Utilisateur.email == email).first()

    def create(self, user: Utilisateur):
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user