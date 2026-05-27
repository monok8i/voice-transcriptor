"""Healthcheck endpoint."""

from fastapi import APIRouter

router = APIRouter(prefix="/healthcheck", tags=["healthcheck"])


@router.get("/")
async def healthcheck():
    """Check the health of the API server."""

    return {"success": True}
