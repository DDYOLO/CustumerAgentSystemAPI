from pydantic import BaseModel
from app.core.schema import to_camel


class KnowledgeArticle(BaseModel):
    model_config = {"alias_generator": to_camel, "populate_by_name": True}

    id: str
    title: str
    category: str
    status: str
    updated_at: str
