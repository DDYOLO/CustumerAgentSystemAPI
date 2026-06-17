from fastapi import APIRouter

from app.schemas.knowledge import KnowledgeArticle
from app.services.mock_data import KNOWLEDGE

router = APIRouter()


@router.get("", response_model=list[KnowledgeArticle])
def list_items() -> list[KnowledgeArticle]:
    return KNOWLEDGE
