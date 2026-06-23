from pydantic import BaseModel
from app.core.schema import to_camel


class SopCandidate(BaseModel):
    model_config = {"alias_generator": to_camel, "populate_by_name": True}

    id: str
    title: str
    category: str
    email_count: int
    confidence: int
    reason: str
    status: str = "observing"
