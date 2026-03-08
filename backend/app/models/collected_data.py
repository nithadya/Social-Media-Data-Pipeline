import uuid
from datetime import datetime, timezone

from sqlalchemy import String, Text, Integer, DateTime, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class CollectedData(Base):
    __tablename__ = "collected_data"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    project_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("projects.id", ondelete="CASCADE"), nullable=False, index=True
    )

    # Source
    platform: Mapped[str] = mapped_column(String(20), nullable=False, index=True)  # twitter, instagram, google
    platform_post_id: Mapped[str | None] = mapped_column(String(255), nullable=True)

    # Content
    content: Mapped[str | None] = mapped_column(Text, nullable=True)
    url: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    media_urls: Mapped[list] = mapped_column(JSON, default=list)
    post_type: Mapped[str | None] = mapped_column(String(50), nullable=True)

    # Author
    author_username: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
    author_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    author_avatar: Mapped[str | None] = mapped_column(String(1000), nullable=True)

    # Engagement
    likes: Mapped[int] = mapped_column(Integer, default=0)
    comments: Mapped[int] = mapped_column(Integer, default=0)
    shares: Mapped[int] = mapped_column(Integer, default=0)
    views: Mapped[int] = mapped_column(Integer, default=0)

    # Metadata
    hashtags: Mapped[list] = mapped_column(JSON, default=list)
    keyword_matched: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)

    # Dates
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    collected_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    project = relationship("Project", back_populates="collected_data")
