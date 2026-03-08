from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class CollectedDataResponse(BaseModel):
    id: str
    platform: str
    platform_post_id: Optional[str]
    content: Optional[str]
    url: Optional[str]
    media_urls: list
    post_type: Optional[str]
    author_username: Optional[str]
    author_name: Optional[str]
    author_avatar: Optional[str]
    likes: int
    comments: int
    shares: int
    views: int
    hashtags: list
    keyword_matched: Optional[str]
    published_at: Optional[datetime]
    collected_at: datetime

    model_config = {"from_attributes": True}


class DataListResponse(BaseModel):
    data: list[CollectedDataResponse]
    total: int
    page: int
    page_size: int


class PlatformStat(BaseModel):
    name: str
    value: int


class DailyTrend(BaseModel):
    date: str
    count: int


class KeywordStat(BaseModel):
    name: str
    value: int


class EngagementSummary(BaseModel):
    total_likes: int
    total_comments: int
    total_shares: int
    total_views: int
    avg_likes: float
    avg_comments: float


class TopAuthor(BaseModel):
    username: str
    count: int
    total_likes: int


class StatsResponse(BaseModel):
    total_posts: int
    platform_distribution: list[PlatformStat]
    daily_trend: list[DailyTrend]
    keyword_distribution: list[KeywordStat]
    engagement: EngagementSummary
    top_authors: list[TopAuthor]
