import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.db.engine import get_session
from app.main import app


@pytest.mark.asyncio
async def test_create_user(client: AsyncClient):
    resp = await client.post("/api/users", json={"email": "ana@example.com", "name": "Ana"})
    assert resp.status_code == 201
    data = resp.json()
    assert data["email"] == "ana@example.com"
    assert data["name"] == "Ana"
    assert "id" in data
    assert "created_at" in data


@pytest.mark.asyncio
async def test_create_user_duplicate_email(client: AsyncClient):
    payload = {"email": "dup@example.com", "name": "User1"}
    resp1 = await client.post("/api/users", json=payload)
    assert resp1.status_code == 201

    resp2 = await client.post("/api/users", json={**payload, "name": "User2"})
    assert resp2.status_code == 409
    assert resp2.json()["detail"] == "Email already registered"


@pytest.mark.asyncio
async def test_get_user(client: AsyncClient):
    resp = await client.post("/api/users", json={"email": "bob@example.com", "name": "Bob"})
    user_id = resp.json()["id"]

    resp = await client.get(f"/api/users/{user_id}")
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == user_id
    assert data["name"] == "Bob"


@pytest.mark.asyncio
async def test_get_user_not_found(client: AsyncClient):
    fake_id = "00000000-0000-0000-0000-000000000000"
    resp = await client.get(f"/api/users/{fake_id}")
    assert resp.status_code == 404
    assert resp.json()["detail"] == "User not found"


@pytest.mark.asyncio
async def test_create_user_missing_fields(client: AsyncClient):
    resp = await client.post("/api/users", json={"email": "no-name@example.com"})
    assert resp.status_code == 422

    resp = await client.post("/api/users", json={"name": "No Email"})
    assert resp.status_code == 422


@pytest.mark.asyncio
async def test_get_user_invalid_uuid(client: AsyncClient):
    resp = await client.get("/api/users/not-a-uuid")
    assert resp.status_code == 422


@pytest.mark.asyncio
async def test_create_user_db_failure_returns_500():
    """When the database has no tables, the API should return 500 (not crash)."""
    broken_engine = create_async_engine("sqlite+aiosqlite:///:memory:", echo=False)
    BrokenSession = async_sessionmaker(broken_engine, class_=AsyncSession, expire_on_commit=False)

    async def _broken_session():
        async with BrokenSession() as session:
            yield session

    app.dependency_overrides[get_session] = _broken_session
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as c:
        resp = await c.post("/api/users", json={"email": "fail@example.com", "name": "Fail"})
    app.dependency_overrides.clear()
    await broken_engine.dispose()

    assert resp.status_code == 500
    assert resp.json()["detail"] == "Internal server error"
