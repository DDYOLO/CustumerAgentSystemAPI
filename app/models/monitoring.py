from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Record(Base):
    __tablename__ = "monitoring_events"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
