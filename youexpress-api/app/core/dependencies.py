from typing import Literal
from fastapi import Query


def pagination_params(
    page: int = Query(1, ge=1, description="Numéro de page"),
    limit: int = Query(10, ge=1, le=100, description="Nombre d'éléments par page"),
    sort_by: str = Query("id", description="Colonne de tri"),
    order: Literal["asc", "desc"] = Query("desc", description="Ordre de tri"),
) -> dict:
    return {
        "skip": (page - 1) * limit,
        "limit": limit,
        "page": page,
        "sort_by": sort_by,
        "order": order,
    }