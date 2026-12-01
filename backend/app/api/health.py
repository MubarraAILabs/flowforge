
from fastapi import APIRouter, Request, HTTPException
from sqlalchemy import text

from app.database import engine

router = APIRouter(
    prefix="/health",
    tags=["Health"]
)

@router.get("/live")
async def liveness():

    return {
        "status": "alive"
    }

@router.get("/ready")
async def readiness(request: Request):

    try:
        async with engine.connect() as connection:
            await connection.execute(text("SELECT 1"))

        await request.app.state.redis.ping()

        return {
            "status": "ready",
            "database": "connected",
            "redis": "connected"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Application dependencies unavailable"
        )