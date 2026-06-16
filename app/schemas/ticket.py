from pydantic import BaseModel, Field


class EmailMessage(BaseModel):
    sender: str
    content: str
    sent_at: str


class Ticket(BaseModel):
    id: str
    subject: str
    customer_email: str
    status: str
    risk_level: str
    updated_at: str


class TicketDetail(Ticket):
    ai_summary: str | None = None
    messages: list[EmailMessage] = Field(default_factory=list)
    sop_match: dict[str, str | int] | None = None
