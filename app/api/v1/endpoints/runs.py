from fastapi import APIRouter

from app.schemas.run import Run, RunTrigger
from app.services.workspace_service import workspace

router = APIRouter()


@router.get("", response_model=list[Run])
def list_runs() -> list[Run]:
    return workspace.runs


@router.post("", response_model=Run)
def trigger_run(payload: RunTrigger) -> Run:
    return workspace.trigger_run(payload.triggered_by_user, payload.max_emails)
