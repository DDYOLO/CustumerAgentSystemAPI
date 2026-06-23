from pydantic import BaseModel
from app.core.schema import to_camel


class Sop(BaseModel):
    model_config = {"alias_generator": to_camel, "populate_by_name": True}

    id: str
    name: str
    category: str
    status: str
    hit_rate: int
    triggers: list[str] = []
    content: str = ""
    updated_at: str = ""


class SopWrite(BaseModel):
    model_config = {"alias_generator": to_camel, "populate_by_name": True}

    name: str
    category: str
    status: str = "draft"
    triggers: list[str] = []
    content: str = ""
