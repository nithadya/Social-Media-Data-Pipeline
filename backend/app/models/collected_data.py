"""
CollectedData model — stores normalized social media posts from all platforms.
Every post (tweet, IG post, FB post) is stored in a unified schema.
"""

import uuid
from datetime import datetime, timezone

from sqlalchemy import (
    String, DateTime, Text, ForeignKey, JSON, Integer, Float
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class CollectedData(Base):
    __tablename__ = "collected_data"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    project_id: Mapped[str] = mapped_column(
        String(36), ForeignKey("projects.id", ondelete="CASCADE"), nullable=False, index=True
    )

    # ── Source platform ──
    platform: Mapped[str] = mapped_column(
        String(20), nullable=False, index=True
    )  # "twitter", "instagram", "facebook"

    # ── Original post identifier ──
    platform_post_id: Mapped[str] = mapped_column(
        String(255), nullable=True, index=True
    )

    # ── Content ──
    text: Mapped[str] = mapped_column(Text, nullable=True)
    url: Mapped[str] = mapped_column(String(500), nullable=True)
    media_urls: Mapped[list] = mapped_column(JSON, nullable=True, default=list)
    post_type: Mapped[str] = mapped_column(
        String(50), nullable=True
    )  # "tweet", "retweet", "post", "reel", "story"

    # ── Author info ──
    author_username: Mapped[str] = mapped_column(String(255), nullable=True, index=True)
    author_display_name: Mapped[str] = mapped_column(String(255), nullable=True)
    author_profile_url: Mapped[str] = mapped_column(String(500), nullable=True)
    author_followers: Mapped[int] = mapped_column(Integer, nullable=True, default=0)
    author_verified: Mapped[bool] = mapped_column(default=False)

    # ── Engagement metrics ──
    likes: Mapped[int] = mapped_column(Integer, default=0)
    comments_count: Mapped[int] = mapped_column(Integer, default=0)
    shares: Mapped[int] = mapped_column(Integer, default=0)  # retweets / reposts
    views: Mapped[int] = mapped_column(Integer, default=0, nullable=True)

    # ── Extracted metadata ──
    hashtags: Mapped[list] = mapped_column(JSON, nullable=True, default=list)
    mentions: Mapped[list] = mapped_column(JSON, nullable=True, default=list)
    language: Mapped[str] = mapped_column(String(10), nullable=True)

    # ── Keyword that matched ──
    matched_keyword: Mapped[str] = mapped_column(String(255), nullable=True, index=True)

    # ── Timestamps ──
    published_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=True)
    collected_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    # Relationships
    project = relationship("Project", back_populates="collected_data")

    def __repr__(self):
        return f"<CollectedData {self.platform}:{self.platform_post_id}>"
