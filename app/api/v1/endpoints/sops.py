from fastapi import APIRouter

from app.schemas.sop import Sop

router = APIRouter()


@router.get("", response_model=list[Sop])
def list_sops() -> list[Sop]:
    return [
        Sop(id="sop-1", name="Shipping delay SOP", category="Shipping", status="published", hit_rate=78),
        Sop(id="sop-2", name="Refund dispute SOP", category="After-sales", status="draft", hit_rate=63),
    ]
