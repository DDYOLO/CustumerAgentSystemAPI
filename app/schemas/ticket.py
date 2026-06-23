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
    category: str = "uncategorized"
    category_label: str = "未分类"
    match_source: str = "unclassified_inbox"
    merged_email_count: int = 1
    reviewer_email: str = ""
    scheduled_send_at: str | None = None
    send_error: str = ""


class TicketDetail(Ticket):
    ai_summary: str | None = None
    extracted_entities: dict[str, str] = Field(default_factory=dict)
    missing_info: list[str] = Field(default_factory=list)
    suggested_actions: list[str] = Field(default_factory=list)
    messages: list[EmailMessage] = Field(default_factory=list)
    sop_match: dict[str, str | int | list[str]] | None = None
    draft: str = ""
    risk_warnings: list[str] = Field(default_factory=list)
    original_email: str = ""
    original_email_cn: str = ""
    order_snapshot: str = ""
    reply_cn: str = ""
    draft_subject: str = ""


class TicketUpdate(ApiModel):
    category: str | None = None
    category_label: str | None = None
    draft: str | None = None
    draft_subject: str | None = None
    reply_cn: str | None = None
    reviewer_email: str | None = None


class TicketAction(ApiModel):
    reviewer_email: str = ""
    scheduled_send_at: str | None = None
    reason: str = ""
