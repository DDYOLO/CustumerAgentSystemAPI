from fastapi import APIRouter

from app.schemas.ticket import Ticket, TicketAction, TicketDetail, TicketUpdate
from app.services.workspace_service import workspace

router = APIRouter()


@router.get("", response_model=list[Ticket])
def list_tickets(status: str | None = None, keyword: str | None = None) -> list[Ticket]:
    return workspace.list_tickets(status=status, keyword=keyword)


@router.get("/{ticket_id}", response_model=TicketDetail)
def get_ticket(ticket_id: str) -> TicketDetail:
    return workspace.get_ticket(ticket_id)


@router.patch("/{ticket_id}", response_model=TicketDetail)
def update_ticket(ticket_id: str, payload: TicketUpdate) -> TicketDetail:
    return workspace.update_ticket(ticket_id, payload)


@router.post("/{ticket_id}/actions/{action}", response_model=TicketDetail)
def ticket_action(ticket_id: str, action: str, payload: TicketAction) -> TicketDetail:
    return workspace.act(ticket_id, action, payload)


@router.get("/meta/categories")
def categories() -> list[dict[str, object]]:
    return workspace.CATEGORIES if hasattr(workspace, "CATEGORIES") else []
