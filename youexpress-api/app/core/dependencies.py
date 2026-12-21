from typing import Literal

from fastapi import Query


def pagination_params(
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(10, ge=1, le=100, description="Items per page"),
    sort_by: str = Query("id", description="Column to sort by"),
    order: Literal["asc", "desc"] = Query("desc", description="Sort order"),
):
    return {
        "skip": (page - 1) * limit,
        "limit": limit,
        "page": page,
        "sort_by": sort_by,
        "order": order,
    }
