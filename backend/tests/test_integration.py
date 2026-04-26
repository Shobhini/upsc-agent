import pytest
from httpx import AsyncClient, ASGITransport
from main import app


async def test_health_endpoint():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        resp = await client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


async def test_chat_off_topic_query():
    """Off-topic queries short-circuit in orchestrator — no Claude call needed."""
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        resp = await client.post(
            "/chat",
            json={"message": "What is the weather in Mumbai", "history": []},
        )
    assert resp.status_code == 200
    assert "UPSC CSE preparation" in resp.text


async def test_chat_empty_message_returns_422():
    """Empty message should fail Pydantic validation (min_length=1)."""
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        resp = await client.post(
            "/chat",
            json={"message": "", "history": []},
        )
    assert resp.status_code == 422


async def test_chat_missing_message_returns_422():
    """Missing message field should fail Pydantic validation."""
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        resp = await client.post(
            "/chat",
            json={"history": []},
        )
    assert resp.status_code == 422
