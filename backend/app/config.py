"""
TalkWatch MVP — Application Configuration
Loads settings from environment variables / .env file.
"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # ── App ──
    APP_NAME: str = "TalkWatch-MVP"
    DEBUG: bool = True
    SECRET_KEY: str = "change-me-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours

    # ── Database ──
    DATABASE_URL: str = "sqlite+aiosqlite:///./talkwatch.db"

    # ── Twitter / X ──
    TWITTER_API_KEY: Optional[str] = None
    TWITTER_API_SECRET: Optional[str] = None
    TWITTER_BEARER_TOKEN: Optional[str] = None

    # ── Apify (Instagram & Facebook) ──
    APIFY_API_TOKEN: Optional[str] = None
    APIFY_INSTAGRAM_ACTOR: str = "apify/instagram-hashtag-scraper"
    APIFY_FACEBOOK_ACTOR: str = "apify/facebook-posts-scraper"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()
