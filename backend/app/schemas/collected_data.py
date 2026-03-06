"""
Collected data schemas — response models for social media data.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class CollectedDataResponse(BaseModel):
    id: str
    project_id: str
    platform: str
    platform_post_id: Optional[str]
    text: Optional[str]
    url: Optional[str]
    media_urls: Optional[list[str]]
    post_type: Optional[str]

    # Author
    author_username: Optional[str]
    author_display_name: Optional[str]
    author_profile_url: Optional[str]
    author_followers: Optional[int]
    author_verified: bool = False

    # Engagement
    likes: int = 0
    comments_count: int = 0
    shares: int = 0
    views: Optional[int] = 0

    # Metadata
    hashtags: Optional[list[str]]
    mentions: Optional[list[str]]
    language: Optional[str]
    matched_keyword: Optional[str]

    # Timestamps
    published_at: Optional[datetime]
    collected_at: datetime

    model_config = {"from_attributes": True}


class CollectedDataListResponse(BaseModel):
    data: list[CollectedDataResponse]
    total: int
    project_id: str
    platform_filter: Optional[str] = None


class CollectionStatusResponse(BaseModel):
    project_id: str
    project_name: str
    status: str
    platforms: list[str]
    keywords: list[str]
    total_collected: int
    per_platform: dict[str, int]  # {"twitter": 120, "instagram": 45, ...}
    message: str
