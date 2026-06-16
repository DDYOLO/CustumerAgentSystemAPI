from fastapi import APIRouter

router = APIRouter()


@router.post("/tickets/{ticket_id}/draft")
def generate_draft(ticket_id: str) -> dict[str, str | list[str]]:
    return {
        "ticket_id": ticket_id,
        "content": "Hello, we received your message. We will check the shipping status and provide an update shortly.",
        "risk_warnings": ["Review policy, amount, and promised timeline before sending."],
    }
