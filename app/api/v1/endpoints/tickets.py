from fastapi import APIRouter

from app.schemas.ticket import Ticket, TicketDetail
from app.services.mock_data import DETAILS, TICKETS

router = APIRouter()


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
    return DETAILS.get(ticket_id, DETAILS["ticket-1"])
