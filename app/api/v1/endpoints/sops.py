from fastapi import APIRouter

from app.schemas.sop import Sop
from app.services.mock_data import SOPS

router = APIRouter()


@router.get("", response_model=list[Sop])
def list_sops() -> list[Sop]:
    return SOPS


@router.get("/{sop_id}", response_model=Sop)
def get_sop(sop_id: str) -> Sop:
    return next((sop for sop in SOPS if sop.id == sop_id), SOPS[0])
