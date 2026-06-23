from pydantic import BaseModel

from app.core.schema import to_camel


class Run(BaseModel):
    model_config = {"alias_generator": to_camel, "populate_by_name": True}

    id: str
    status: str
    stage: str
    triggered_by: str
    triggered_by_user: str = ""
    started_at: str
    finished_at: str | None = None
    candidates_count: int = 0
    processed_count: int = 0
    skipped_count: int = 0
    drafts_created: int = 0
    error_count: int = 0


class RunTrigger(BaseModel):
    model_config = {"alias_generator": to_camel, "populate_by_name": True}

    triggered_by_user: str = ""
    max_emails: int = 200
    unseen_only: bool = True
