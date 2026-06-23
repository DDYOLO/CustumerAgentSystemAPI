from fastapi import APIRouter

from app.schemas.sop_candidate import SopCandidate
from app.schemas.sop import Sop
from app.services.workspace_service import workspace

router = APIRouter()


@router.get("", response_model=list[SopCandidate])
def list_items() -> list[SopCandidate]:
    return list(workspace.candidates.values())


@router.post("/{candidate_id}/promote", response_model=Sop)
def promote(candidate_id: str) -> Sop:
    return workspace.promote_candidate(candidate_id)


@router.post("/{candidate_id}/reject", response_model=SopCandidate)
def reject(candidate_id: str) -> SopCandidate:
    candidate = workspace.candidates[candidate_id]
    row = candidate.model_copy(update={"status": "rejected"})
    workspace.candidates[candidate_id] = row
    return row
