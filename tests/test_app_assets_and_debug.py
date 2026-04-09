from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_frontend_asset_routes_available():
    assert client.get("/").status_code == 200
    assert client.get("/app.js").status_code == 200
    assert client.get("/style.css").status_code == 200
    assert client.get("/static/i18n/en.json").status_code == 200


def test_debug_send_test_email_disabled_by_default(monkeypatch):
    monkeypatch.delenv("ENABLE_DEBUG_ENDPOINTS", raising=False)

    resp = client.post(
        "/debug/send-test-email",
        json={"to": ["someone@example.com"], "subject": "x", "body": "y"},
    )

    assert resp.status_code == 404
