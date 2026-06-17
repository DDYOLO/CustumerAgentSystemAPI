from fastapi import APIRouter

from app.schemas.sop_candidate import SopCandidate
from app.services.mock_data import SOP_CANDIDATES

router = APIRouter()


@router.get("", response_model=list[SopCandidate])
def list_items() -> list[SopCandidate]:
    return SOP_CANDIDATES
