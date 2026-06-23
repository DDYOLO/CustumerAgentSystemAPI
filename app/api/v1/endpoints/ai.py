from fastapi import APIRouter
from app.services.workspace_service import workspace

router = APIRouter()


@router.post("/tickets/{ticket_id}/draft")
def generate_draft(ticket_id: str) -> dict[str, str | list[str]]:
    detail = workspace.get_ticket(ticket_id)
    return {
        "ticketId": ticket_id,
        "content": detail.draft,
        "riskWarnings": detail.risk_warnings,
    }
