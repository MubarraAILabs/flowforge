
from contextlib import asynccontextmanager

from fastapi import FastAPI
from redis.asyncio import Redis

from app.config import settings
from app.database import engine
from app.api.health import router as health_router

@asynccontextmanager
async def lifespan(app: FastAPI):

    app.state.redis = Redis.from_url(
        settings.REDIS_URL,
        decode_responses=True
    )

    yield

    await app.state.redis.aclose()
    await engine.dispose()

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(health_router)

@app.get("/")
async def root():

    return {
        "application": "FlowForge",
        "status": "running"
    }