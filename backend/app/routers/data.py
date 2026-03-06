"""
Data router — endpoints to view collected data and trigger re-collection.
"""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, Query
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User
from app.models.project import Project
from app.models.collected_data import CollectedData
from app.schemas.collected_data import (
    CollectedDataResponse,
    CollectedDataListResponse,
    CollectionStatusResponse,
)
from app.utils.security import get_current_user

router = APIRouter(prefix="/api/projects/{project_id}/data", tags=["Collected Data"])


# ───────────────── GET COLLECTED DATA ─────────────────

@router.get(
    "",
    response_model=CollectedDataListResponse,
    summary="Get collected data for a project",
)
async def get_collected_data(
    project_id: str,
    platform: Optional[str] = Query(None, description="Filter by platform: twitter, instagram, facebook"),
    keyword: Optional[str] = Query(None, description="Filter by matched keyword"),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=500),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Retrieve collected social media data for a project.
    Supports pagination and filtering by platform or keyword.
    """
    # Verify project ownership
    proj_result = await db.execute(
        select(Project).where(
            Project.id == project_id,
            Project.user_id == current_user.id,
        )
    )
    if not proj_result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Project not found")

    # Build query
    query = select(CollectedData).where(CollectedData.project_id == project_id)
    count_query = select(func.count(CollectedData.id)).where(
        CollectedData.project_id == project_id
    )

    if platform:
        query = query.where(CollectedData.platform == platform.lower())
        count_query = count_query.where(CollectedData.platform == platform.lower())

    if keyword:
        query = query.where(CollectedData.matched_keyword == keyword.lower())
        count_query = count_query.where(CollectedData.matched_keyword == keyword.lower())

    # Order by published_at descending (newest first)
    query = query.order_by(CollectedData.published_at.desc())
    query = query.offset(skip).limit(limit)

    result = await db.execute(query)
    data = result.scalars().all()

    total_result = await db.execute(count_query)
    total = total_result.scalar() or 0

    return CollectedDataListResponse(
        data=[CollectedDataResponse.model_validate(d) for d in data],
        total=total,
        project_id=project_id,
        platform_filter=platform,
    )


# ───────────────── COLLECTION STATUS ──────────────────

@router.get(
    "/status",
    response_model=CollectionStatusResponse,
    summary="Get data collection status for a project",
)
async def get_collection_status(
    project_id: str,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Check the data collection status and per-platform counts."""
    result = await db.execute(
        select(Project).where(
            Project.id == project_id,
            Project.user_id == current_user.id,
        )
    )
    project = result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    # Get total count
    total_result = await db.execute(
        select(func.count(CollectedData.id)).where(
            CollectedData.project_id == project_id
        )
    )
    total = total_result.scalar() or 0

    # Get per-platform counts
    platform_counts = {}
    for platform in project.platforms:
        count_result = await db.execute(
            select(func.count(CollectedData.id)).where(
                CollectedData.project_id == project_id,
                CollectedData.platform == platform,
            )
        )
        platform_counts[platform] = count_result.scalar() or 0

    status_messages = {
        "created": "Project created. Data collection starting...",
        "collecting": "Data collection in progress...",
        "completed": f"Data collection complete. {total} posts collected.",
        "failed": "Data collection failed. Check logs for details.",
        "paused": "Data collection is paused.",
    }

    return CollectionStatusResponse(
        project_id=project.id,
        project_name=project.name,
        status=project.status,
        platforms=project.platforms,
        keywords=project.keywords,
        total_collected=total,
        per_platform=platform_counts,
        message=status_messages.get(project.status, "Unknown status"),
    )


# ───────────────── RE-COLLECT DATA ────────────────────

@router.post(
    "/recollect",
    response_model=CollectionStatusResponse,
    summary="Trigger data re-collection for a project",
)
async def recollect_data(
    project_id: str,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """
    Trigger a new data collection round for the project.
    Existing data is kept — only new posts are added (deduplication applied).
    """
    result = await db.execute(
        select(Project).where(
            Project.id == project_id,
            Project.user_id == current_user.id,
        )
    )
    project = result.scalar_one_or_none()
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    if project.status == "collecting":
        raise HTTPException(
            status_code=409,
            detail="Data collection already in progress",
        )

    # Trigger background collection
    from app.services.data_collector import collect_data_for_project

    background_tasks.add_task(collect_data_for_project, project.id)

    # Get current counts for response
    total_result = await db.execute(
        select(func.count(CollectedData.id)).where(
            CollectedData.project_id == project_id
        )
    )
    total = total_result.scalar() or 0

    platform_counts = {}
    for platform in project.platforms:
        count_result = await db.execute(
            select(func.count(CollectedData.id)).where(
                CollectedData.project_id == project_id,
                CollectedData.platform == platform,
            )
        )
        platform_counts[platform] = count_result.scalar() or 0

    return CollectionStatusResponse(
        project_id=project.id,
        project_name=project.name,
        status="collecting",
        platforms=project.platforms,
        keywords=project.keywords,
        total_collected=total,
        per_platform=platform_counts,
        message="Re-collection started. New posts will be collected and added.",
    )
