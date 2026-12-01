from typing import Annotated

import redis.asyncio as aioredis
from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db, get_redis

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    status: str
    postgres: str
    pgvector: bool
    redis: str


@router.get("/health", response_model=HealthResponse)
async def health_check(
    db: Annotated[AsyncSession, Depends(get_db)],
    redis: Annotated[aioredis.Redis, Depends(get_redis)],
) -> JSONResponse:
    """Verify PostgreSQL (with pgvector) and Redis connectivity."""
    postgres_status = "disconnected"
    pgvector_enabled = False
    redis_status = "disconnected"

    try:
        await db.execute(text("SELECT 1"))
        postgres_status = "connected"
        vec_result = await db.execute(
            text("SELECT EXISTS(SELECT 1 FROM pg_extension WHERE extname = 'vector')")
        )
        pgvector_enabled = bool(vec_result.scalar())
    except (SQLAlchemyError, OSError, RuntimeError):
        postgres_status = "error"

    try:
        pong = await redis.ping()
        redis_status = "connected" if pong else "error"
    except (aioredis.RedisError, OSError, RuntimeError):
        redis_status = "error"

    overall = (
        "ok"
        if postgres_status == "connected" and pgvector_enabled and redis_status == "connected"
        else "degraded"
    )
    http_code = status.HTTP_200_OK if overall == "ok" else status.HTTP_503_SERVICE_UNAVAILABLE

    return JSONResponse(
        status_code=http_code,
        content=HealthResponse(
            status=overall,
            postgres=postgres_status,
            pgvector=pgvector_enabled,
            redis=redis_status,
        ).model_dump(),
    )
