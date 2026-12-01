from unittest.mock import AsyncMock, MagicMock

from fastapi.testclient import TestClient

from app.db.session import get_db, get_redis
from app.main import app


def test_health_ok() -> None:
    """Health endpoint returns 200 when Postgres, pgvector, and Redis are healthy."""
    mock_db = AsyncMock()
    mock_vec_result = MagicMock()
    mock_vec_result.scalar.return_value = True
    mock_db.execute.side_effect = [MagicMock(), mock_vec_result]

    mock_redis = AsyncMock()
    mock_redis.ping.return_value = True

    async def override_db():
        yield mock_db

    async def override_redis():
        return mock_redis

    app.dependency_overrides[get_db] = override_db
    app.dependency_overrides[get_redis] = override_redis

    try:
        client = TestClient(app)
        response = client.get("/api/v1/health")
        assert response.status_code == 200
        assert response.json() == {
            "status": "ok",
            "postgres": "connected",
            "pgvector": True,
            "redis": "connected",
        }
    finally:
        app.dependency_overrides.clear()


def test_health_degraded_when_services_fail() -> None:
    """Health endpoint returns 503 when Postgres or Redis fails."""
    mock_db = AsyncMock()
    mock_db.execute.side_effect = RuntimeError("connection refused")

    mock_redis = AsyncMock()
    mock_redis.ping.side_effect = RuntimeError("redis down")

    async def override_db():
        yield mock_db

    async def override_redis():
        return mock_redis

    app.dependency_overrides[get_db] = override_db
    app.dependency_overrides[get_redis] = override_redis

    try:
        client = TestClient(app)
        response = client.get("/api/v1/health")
        assert response.status_code == 503
        assert response.json() == {
            "status": "degraded",
            "postgres": "error",
            "pgvector": False,
            "redis": "error",
        }
    finally:
        app.dependency_overrides.clear()
