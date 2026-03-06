"""
Project schemas — request/response models for project CRUD.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


# ── Allowed platform choices ──
ALLOWED_PLATFORMS = ["twitter", "instagram", "facebook"]


# ── Request schemas ──

class ProjectCreate(BaseModel):
    """Schema for creating a new project."""
    name: str = Field(..., min_length=1, max_length=255, examples=["Brand Monitor Q1"])
    description: Optional[str] = Field(None, max_length=2000, examples=["Track mentions of our brand"])
    keywords: list[str] = Field(
        ...,
        min_length=1,
        max_length=20,
        examples=[["python", "fastapi", "backend"]],
        description="1–20 keywords to monitor",
    )
    start_date: datetime = Field(..., examples=["2026-01-01T00:00:00Z"])
    end_date: datetime = Field(..., examples=["2026-03-01T00:00:00Z"])
    platforms: list[str] = Field(
        ...,
        min_length=1,
        examples=[["twitter", "instagram"]],
        description=f"Platforms to collect from. Allowed: {ALLOWED_PLATFORMS}",
    )


class ProjectUpdate(BaseModel):
    """Schema for updating an existing project (all fields optional)."""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=2000)
    keywords: Optional[list[str]] = Field(None, min_length=1, max_length=20)
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    platforms: Optional[list[str]] = None


# ── Response schemas ──

class ProjectResponse(BaseModel):
    id: str
    user_id: str
    name: str
    description: Optional[str]
    keywords: list[str]
    start_date: datetime
    end_date: datetime
    platforms: list[str]
    status: str
    created_at: datetime
    updated_at: datetime
    data_count: int = 0  # total collected data items

    model_config = {"from_attributes": True}


class ProjectListResponse(BaseModel):
    projects: list[ProjectResponse]
    total: int
