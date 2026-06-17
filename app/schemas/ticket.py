from pydantic import BaseModel, Field
from app.core.schema import to_camel


class ApiModel(BaseModel):
    model_config = {"alias_generator": to_camel, "populate_by_name": True}


class EmailMessage(ApiModel):
    id: str
    sender: str
    recipient: str
    content: str
    sent_at: str


class Ticket(ApiModel):
    id: str
    subject: str
    customer_email: str
    status: str
    priority: str
    risk_level: str
    intent: str
    language: str
    updated_at: str


class TicketDetail(Ticket):
    ai_summary: str | None = None
    extracted_entities: dict[str, str] = Field(default_factory=dict)
    missing_info: list[str] = Field(default_factory=list)
    suggested_actions: list[str] = Field(default_factory=list)
    messages: list[EmailMessage] = Field(default_factory=list)
    sop_match: dict[str, str | int | list[str]] | None = None
    draft: str = ""
    risk_warnings: list[str] = Field(default_factory=list)
