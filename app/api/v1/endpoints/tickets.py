from fastapi import APIRouter

from app.schemas.ticket import EmailMessage, Ticket, TicketDetail

router = APIRouter()

TICKETS = [
    Ticket(id="ticket-1", subject="Shipping delay", customer_email="customer@example.com", status="pending", risk_level="high", updated_at="2026-06-17 10:20"),
    Ticket(id="ticket-2", subject="Invoice update", customer_email="buyer@example.com", status="draft_ready", risk_level="medium", updated_at="2026-06-17 09:42"),
]


@router.get("", response_model=list[Ticket])
def list_tickets(status: str | None = None, keyword: str | None = None) -> list[Ticket]:
    result = TICKETS
    if status:
        result = [ticket for ticket in result if ticket.status == status]
    if keyword:
        result = [ticket for ticket in result if keyword in ticket.subject]
    return result


@router.get("/{ticket_id}", response_model=TicketDetail)
def get_ticket(ticket_id: str) -> TicketDetail:
    ticket = next((item for item in TICKETS if item.id == ticket_id), TICKETS[0])
    return TicketDetail(
        **ticket.model_dump(),
        ai_summary="The customer reports a delayed order. Check tracking and prepare a compensation response.",
        messages=[
            EmailMessage(sender="customer@example.com", content="My order has not arrived. Please help.", sent_at="10:20"),
            EmailMessage(sender="support@example.com", content="We received your message and will check it.", sent_at="10:36"),
        ],
        sop_match={"name": "Shipping delay SOP", "score": 86},
    )
