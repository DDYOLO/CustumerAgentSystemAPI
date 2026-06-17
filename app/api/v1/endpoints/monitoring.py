from fastapi import APIRouter

from app.schemas.monitoring import MonitoringSummary

router = APIRouter()


@router.get("/summary", response_model=MonitoringSummary)
def summary() -> MonitoringSummary:
    return MonitoringSummary(
        pending_tickets=24,
        high_risk_tickets=3,
        sop_hit_rate=78,
        ai_calls=186,
        avg_first_response_minutes=18,
    )
