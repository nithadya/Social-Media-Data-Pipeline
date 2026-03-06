"""
Project model — stores user-created monitoring projects.
Keywords, timeframe, and platforms are stored as JSON columns.
"""

import uuid
from datetime import datetime, timezone

from sqlalchemy import String, DateTime, Text, ForeignKey, JSON, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.database import Base


class ProjectStatus(str, enum.Enum):
    CREATED = "created"
    COLLECTING = "collecting"
    COMPLETED = "completed"
    FAILED = "failed"
    PAUSED = "paused"


class Project(Base):
    __tablename__ = "projects"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    user_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=True)

    # Multiple keywords stored as JSON array: ["keyword1", "keyword2"]
    keywords: Mapped[list] = mapped_column(JSON, nullable=False, default=list)

    # Timeframe
    start_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    end_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)

    # Platforms stored as JSON array: ["twitter", "instagram", "facebook"]
    platforms: Mapped[list] = mapped_column(JSON, nullable=False, default=list)

    # Status of data collection
    status: Mapped[str] = mapped_column(
        String(20), default=ProjectStatus.CREATED.value
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    # Relationships
    owner = relationship("User", back_populates="projects")
    collected_data = relationship(
        "CollectedData", back_populates="project", cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Project {self.name}>"
