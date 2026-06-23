from fastapi import APIRouter

from app.schemas.sop import Sop, SopWrite
from app.services.workspace_service import workspace

router = APIRouter()


@router.get("", response_model=list[Sop])
def list_sops() -> list[Sop]:
    return list(workspace.sops.values())


@router.get("/{sop_id}", response_model=Sop)
def get_sop(sop_id: str) -> Sop:
    if sop_id not in workspace.sops:
        from fastapi import HTTPException
        raise HTTPException(404, "SOP not found")
    return workspace.sops[sop_id]


@router.post("", response_model=Sop)
def create_sop(payload: SopWrite) -> Sop:
    return workspace.create_sop(payload)


@router.put("/{sop_id}", response_model=Sop)
def update_sop(sop_id: str, payload: SopWrite) -> Sop:
    return workspace.update_sop(sop_id, payload)


@router.delete("/{sop_id}")
def delete_sop(sop_id: str) -> dict[str, bool]:
    if sop_id in workspace.sops:
        workspace.sops[sop_id] = workspace.sops[sop_id].model_copy(update={"status": "archived"})
    return {"ok": True}
