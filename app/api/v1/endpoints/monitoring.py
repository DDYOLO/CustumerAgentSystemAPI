from fastapi import APIRouter

from app.schemas.monitoring import MonitoringSummary
from app.services.workspace_service import workspace

router = APIRouter()


@router.get("/summary", response_model=MonitoringSummary)
def summary() -> MonitoringSummary:
    return MonitoringSummary(
        pending_tickets=sum(1 for item in workspace.tickets.values() if item.status == "pending_review"),
        high_risk_tickets=sum(1 for item in workspace.tickets.values() if item.risk_level in {"high", "critical"}),
        sop_hit_rate=round(100 * sum(1 for item in workspace.tickets.values() if item.match_source != "llm_fallback") / max(1, len(workspace.tickets))),
        ai_calls=186,
        avg_first_response_minutes=18,
    )
