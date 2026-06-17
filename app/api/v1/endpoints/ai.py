from fastapi import APIRouter
from app.services.mock_data import DETAILS

router = APIRouter()


@router.post("/tickets/{ticket_id}/draft")
def generate_draft(ticket_id: str) -> dict[str, str | list[str]]:
    detail = DETAILS.get(ticket_id, DETAILS["ticket-1"])
    return {
        "ticketId": ticket_id,
        "content": detail.draft,
        "riskWarnings": detail.risk_warnings,
    }
