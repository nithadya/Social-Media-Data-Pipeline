from datetime import date, datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, field_validator, model_validator


class TimeframeType(str, Enum):
    LAST_24_HOURS = "last_24_hours"
    LAST_7_DAYS = "last_7_days"
    LAST_30_DAYS = "last_30_days"
    LAST_90_DAYS = "last_90_days"
    CUSTOM = "custom"


ALLOWED_PLATFORMS = {"twitter", "instagram", "google"}


class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None
    keywords: list[str]
    platforms: list[str]
    timeframe_type: TimeframeType
    start_date: Optional[date] = None
    end_date: Optional[date] = None

    @field_validator("keywords")
    @classmethod
    def keywords_not_empty(cls, v: list[str]) -> list[str]:
        cleaned = [k.strip() for k in v if k.strip()]
        if not cleaned:
            raise ValueError("At least one keyword is required")
        return cleaned

    @field_validator("platforms")
    @classmethod
    def platforms_valid(cls, v: list[str]) -> list[str]:
        cleaned = [p.strip().lower() for p in v if p.strip()]
        if not cleaned:
            raise ValueError("At least one platform is required")
        invalid = set(cleaned) - ALLOWED_PLATFORMS
        if invalid:
            raise ValueError(f"Invalid platforms: {invalid}. Allowed: {ALLOWED_PLATFORMS}")
        return cleaned

    @model_validator(mode="after")
    def validate_custom_dates(self):
        if self.timeframe_type == TimeframeType.CUSTOM:
            if not self.start_date or not self.end_date:
                raise ValueError("start_date and end_date are required for custom timeframe")
            if self.start_date > self.end_date:
                raise ValueError("start_date must be before end_date")
        return self


class ProjectResponse(BaseModel):
    id: str
    name: str
    description: Optional[str]
    keywords: list[str]
    platforms: list[str]
    timeframe_type: str
    start_date: Optional[date]
    end_date: Optional[date]
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}


class ProjectListResponse(BaseModel):
    projects: list[ProjectResponse]
    total: int
