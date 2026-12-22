from typing import Literal

from fastapi import Depends, HTTPException, Query
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import decode_access_token
from app.modules.auth.models import RoleEnum, Utilisateur

security = HTTPBearer(auto_error=False)


def pagination_params(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    sort_by: str = Query("id"),
    order: Literal["asc", "desc"] = Query("desc"),
):
    return {
        "skip": (page - 1) * limit,
        "limit": limit,
        "page": page,
        "sort_by": sort_by,
        "order": order,
    }


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security),db: Session = Depends(get_db),):
    if not credentials:
        raise HTTPException(status_code=401, detail="Not authenticated")

    try:
        payload = decode_access_token(credentials.credentials)
        user_id = int(payload["sub"])
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    user = db.query(Utilisateur).filter(Utilisateur.id == user_id).first()
    if not user or not user.actif:
        raise HTTPException(status_code=401, detail="User not found or inactive")

    return user


def require_roles(*roles: RoleEnum):
    def check(user: Utilisateur = Depends(get_current_user)):
        if user.role not in roles:
            raise HTTPException(status_code=403, detail="Access denied")
        return user

    return check