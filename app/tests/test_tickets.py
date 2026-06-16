from fastapi.testclient import TestClient

from app.main import app


def test_list_tickets() -> None:
    client = TestClient(app)
    response = client.get("/api/v1/tickets")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
