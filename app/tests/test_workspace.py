from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_review_workflow() -> None:
    tickets = client.get("/api/v1/tickets").json()
    assert tickets and "categoryLabel" in tickets[0]

    ticket_id = tickets[0]["id"]
    updated = client.patch(
        f"/api/v1/tickets/{ticket_id}",
        json={"draft": "A reviewed answer", "reviewerEmail": "reviewer@example.com"},
    )
    assert updated.status_code == 200
    assert updated.json()["draft"] == "A reviewed answer"

    approved = client.post(
        f"/api/v1/tickets/{ticket_id}/actions/approve",
        json={"reviewerEmail": "reviewer@example.com"},
    )
    assert approved.json()["status"] == "approved"


def test_sop_candidate_can_be_promoted() -> None:
    candidates = client.get("/api/v1/sop-candidates").json()
    response = client.post(f"/api/v1/sop-candidates/{candidates[0]['id']}/promote")
    assert response.status_code == 200
    assert response.json()["status"] == "draft"


def test_manual_run_is_auditable() -> None:
    response = client.post(
        "/api/v1/runs",
        json={"triggeredByUser": "qa@example.com", "maxEmails": 20, "unseenOnly": True},
    )
    assert response.status_code == 200
    assert response.json()["status"] == "success"
