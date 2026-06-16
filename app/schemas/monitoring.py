from pydantic import BaseModel


class MonitoringSummary(BaseModel):
    pending_tickets: int
    high_risk_tickets: int
    sop_hit_rate: int
    ai_calls: int
