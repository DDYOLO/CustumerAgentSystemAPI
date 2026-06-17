from pydantic import BaseModel
from app.core.schema import to_camel


class MonitoringSummary(BaseModel):
    model_config = {"alias_generator": to_camel, "populate_by_name": True}

    pending_tickets: int
    high_risk_tickets: int
    sop_hit_rate: int
    ai_calls: int
    avg_first_response_minutes: int
