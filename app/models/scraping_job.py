
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey
)

from sqlalchemy.sql import func

from app.database import Base


class ScrapingJob(Base):

    __tablename__ = "scraping_jobs"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    source_id = Column(
        Integer,
        ForeignKey("data_sources.id"),
        nullable=False
    )

    status = Column(
        String(50),
        default="pending"
    )

    records_collected = Column(
        Integer,
        default=0
    )

    records_saved = Column(
        Integer,
        default=0
    )

    error_message = Column(
        String(2000),
        nullable=True
    )

    started_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    completed_at = Column(
        DateTime(timezone=True),
        nullable=True
    )
