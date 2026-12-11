from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


def test_search_by_name_is_case_insensitive():
    resp = client.get("/users/search", params={"q": "alice"})
    data = resp.json()
    assert data["count"] == 1
    assert data["users"][0]["name"] == "Alice Nguyen"


def test_search_by_role_and_active():
    resp = client.get("/users/search", params={"role": "editor", "active": True})
    assert resp.json()["count"] == 2


def test_search_no_match_returns_empty():
    resp = client.get("/users/search", params={"q": "zzz"})
    assert resp.json() == {"count": 0, "users": []}


def test_report_counts():
    resp = client.get("/reports/users-by-role")
    data = resp.json()
    assert data["total"] == 6
    assert data["active"] == 4
    assert data["by_role"]["editor"] == 2
