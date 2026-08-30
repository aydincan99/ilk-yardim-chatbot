from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_headers_and_cors():
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.headers.get("X-Content-Type-Options") == "nosniff"
    assert resp.headers.get("X-Frame-Options") == "DENY"


def test_chat_rejects_too_long():
    resp = client.post("/api/chat", json={"message": "x" * 500})
    assert resp.status_code == 422


def test_chat_ok():
    resp = client.post("/api/chat", json={"message": "elim yandı"})
    assert resp.status_code == 200
    assert "answer" in resp.json()


def test_cors_not_wildcard():
    resp = client.options(
        "/api/chat",
        headers={"Origin": "https://evil.example", "Access-Control-Request-Method": "POST"},
    )
    assert resp.headers.get("access-control-allow-origin") != "*"
    assert resp.headers.get("access-control-allow-origin") != "https://evil.example"
