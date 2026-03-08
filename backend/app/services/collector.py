import logging
from datetime import datetime, timedelta, timezone

from sqlalchemy.ext.asyncio import AsyncSession

from app.database import AsyncSessionLocal
from app.models.collected_data import CollectedData
from app.models.project import Project
from app.services.twitter_collector import collect_twitter
from app.services.instagram_collector import collect_instagram
from app.services.google_collector import collect_google

logger = logging.getLogger(__name__)


def resolve_date_range(project: Project) -> tuple[datetime, datetime]:
    """Convert timeframe_type + optional dates into actual datetime range."""
    now = datetime.now(timezone.utc)
    mapping = {
        "last_24_hours": timedelta(hours=24),
        "last_7_days": timedelta(days=7),
        "last_30_days": timedelta(days=30),
        "last_90_days": timedelta(days=90),
    }
    if project.timeframe_type in mapping:
        return now - mapping[project.timeframe_type], now

    # custom
    start = datetime.combine(project.start_date, datetime.min.time(), tzinfo=timezone.utc)
    end = datetime.combine(project.end_date, datetime.max.time(), tzinfo=timezone.utc)
    return start, end


PLATFORM_COLLECTORS = {
    "twitter": collect_twitter,
    "instagram": collect_instagram,
    "google": collect_google,
}


async def run_collection(project_id: str):
    """Background task: collect data for a project from all selected platforms."""
    async with AsyncSessionLocal() as db:
        project = await db.get(Project, project_id)
        if not project:
            logger.error(f"Project {project_id} not found")
            return

        project.status = "collecting"
        await db.commit()

        start_date, end_date = resolve_date_range(project)
        total_collected = 0

        try:
            for platform in project.platforms:
                collector = PLATFORM_COLLECTORS.get(platform)
                if not collector:
                    logger.warning(f"No collector for platform: {platform}")
                    continue

                results = await collector(
                    keywords=project.keywords,
                    start_date=start_date,
                    end_date=end_date,
                )

                for item in results:
                    record = CollectedData(project_id=project_id, **item)
                    db.add(record)

                total_collected += len(results)

            await db.commit()
            project.status = "completed"
            logger.info(f"Project {project_id}: collected {total_collected} items")
        except Exception as e:
            logger.error(f"Collection failed for project {project_id}: {e}")
            project.status = "failed"
        finally:
            await db.commit()
