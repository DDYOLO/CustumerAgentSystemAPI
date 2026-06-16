from pydantic import BaseModel


class Sop(BaseModel):
    id: str
    name: str
    category: str
    status: str
    hit_rate: int
