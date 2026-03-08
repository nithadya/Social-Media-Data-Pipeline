import uuid
from datetime import datetime, timezone

from sqlalchemy import String, Text, DateTime, Date, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Project(Base):
    __tablename__ = "projects"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id: Mapped[str] = mapped_column(String(36), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Search config
    keywords: Mapped[list] = mapped_column(JSON, default=list)
    platforms: Mapped[list] = mapped_column(JSON, default=list)

    # Timeframe
    timeframe_type: Mapped[str] = mapped_column(String(20), nullable=False)  # last_7_days, last_30_days, last_90_days, custom
    start_date = mapped_column(Date, nullable=True)
    end_date = mapped_column(Date, nullable=True)

    # Status
    status: Mapped[str] = mapped_column(String(20), default="pending")  # pending, collecting, completed, failed
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    owner = relationship("User", back_populates="projects")
    collected_data = relationship("CollectedData", back_populates="project", cascade="all, delete-orphan")
    chat_sessions = relationship("ChatSession", back_populates="project", cascade="all, delete-orphan")
