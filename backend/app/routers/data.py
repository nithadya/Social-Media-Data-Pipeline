from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select, func, cast, Date
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.collected_data import CollectedData
from app.models.project import Project
from app.models.user import User
from app.schemas.collected_data import (
    CollectedDataResponse,
    DataListResponse,
    StatsResponse,
    PlatformStat,
    DailyTrend,
    KeywordStat,
    EngagementSummary,
    TopAuthor,
)
from app.utils.security import get_current_user

router = APIRouter(prefix="/api/projects/{project_id}/data", tags=["Data"])


async def _verify_project(project_id: str, user: User, db: AsyncSession) -> Project:
    project = await db.get(Project, project_id)
    if not project or project.user_id != user.id:
        raise HTTPException(status_code=404, detail="Project not found")
    return project


@router.get("/", response_model=DataListResponse)
async def get_data(
    project_id: str,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    platform: str | None = None,
    keyword: str | None = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    await _verify_project(project_id, current_user, db)

    query = select(CollectedData).where(CollectedData.project_id == project_id)
    count_query = select(func.count()).where(CollectedData.project_id == project_id)

    if platform:
        query = query.where(CollectedData.platform == platform)
        count_query = count_query.where(CollectedData.platform == platform)
    if keyword:
        query = query.where(CollectedData.keyword_matched == keyword)
        count_query = count_query.where(CollectedData.keyword_matched == keyword)

    total_result = await db.execute(count_query)
    total = total_result.scalar() or 0

    query = query.order_by(CollectedData.collected_at.desc())
    query = query.offset((page - 1) * page_size).limit(page_size)

    result = await db.execute(query)
    items = result.scalars().all()

    return DataListResponse(
        data=[CollectedDataResponse.model_validate(item) for item in items],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get("/stats", response_model=StatsResponse)
async def get_stats(
    project_id: str,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    await _verify_project(project_id, current_user, db)

    base = CollectedData.project_id == project_id

    # Total posts
    total_result = await db.execute(select(func.count()).where(base))
    total_posts = total_result.scalar() or 0

    if total_posts == 0:
        return StatsResponse(
            total_posts=0,
            platform_distribution=[],
            daily_trend=[],
            keyword_distribution=[],
            engagement=EngagementSummary(
                total_likes=0, total_comments=0, total_shares=0,
                total_views=0, avg_likes=0, avg_comments=0,
            ),
            top_authors=[],
        )

    # Platform distribution
    platform_result = await db.execute(
        select(CollectedData.platform, func.count().label("cnt"))
        .where(base)
        .group_by(CollectedData.platform)
    )
    platform_dist = [PlatformStat(name=r[0], value=r[1]) for r in platform_result.all()]

    # Daily trend
    daily_result = await db.execute(
        select(
            cast(CollectedData.published_at, Date).label("day"),
            func.count().label("cnt"),
        )
        .where(base)
        .where(CollectedData.published_at.isnot(None))
        .group_by("day")
        .order_by("day")
    )
    daily_trend = [DailyTrend(date=str(r[0]), count=r[1]) for r in daily_result.all()]

    # Keyword distribution
    keyword_result = await db.execute(
        select(CollectedData.keyword_matched, func.count().label("cnt"))
        .where(base)
        .where(CollectedData.keyword_matched.isnot(None))
        .group_by(CollectedData.keyword_matched)
    )
    keyword_dist = [KeywordStat(name=r[0], value=r[1]) for r in keyword_result.all()]

    # Engagement summary
    eng_result = await db.execute(
        select(
            func.coalesce(func.sum(CollectedData.likes), 0),
            func.coalesce(func.sum(CollectedData.comments), 0),
            func.coalesce(func.sum(CollectedData.shares), 0),
            func.coalesce(func.sum(CollectedData.views), 0),
            func.coalesce(func.avg(CollectedData.likes), 0),
            func.coalesce(func.avg(CollectedData.comments), 0),
        ).where(base)
    )
    eng = eng_result.one()
    engagement = EngagementSummary(
        total_likes=int(eng[0]),
        total_comments=int(eng[1]),
        total_shares=int(eng[2]),
        total_views=int(eng[3]),
        avg_likes=round(float(eng[4]), 1),
        avg_comments=round(float(eng[5]), 1),
    )

    # Top authors
    author_result = await db.execute(
        select(
            CollectedData.author_username,
            func.count().label("cnt"),
            func.coalesce(func.sum(CollectedData.likes), 0).label("total_likes"),
        )
        .where(base)
        .where(CollectedData.author_username.isnot(None))
        .where(CollectedData.author_username != "")
        .group_by(CollectedData.author_username)
        .order_by(func.count().desc())
        .limit(10)
    )
    top_authors = [
        TopAuthor(username=r[0], count=r[1], total_likes=int(r[2]))
        for r in author_result.all()
    ]

    return StatsResponse(
        total_posts=total_posts,
        platform_distribution=platform_dist,
        daily_trend=daily_trend,
        keyword_distribution=keyword_dist,
        engagement=engagement,
        top_authors=top_authors,
    )
