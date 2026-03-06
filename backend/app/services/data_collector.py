"""
Data Collection Orchestrator
─────────────────────────────
Coordinates data collection across all selected platforms for a project.
Called as a FastAPI BackgroundTask when a project is created.

Flow:
  1. Load the project from DB
  2. For each selected platform, call the appropriate collector
  3. Normalize & deduplicate results
  4. Store in the collected_data table
  5. Update project status
"""

import logging
from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import async_session
from app.models.project import Project, ProjectStatus
from app.models.collected_data import CollectedData
from app.services.twitter_collector import TwitterCollector
from app.services.instagram_collector import InstagramCollector
from app.services.facebook_collector import FacebookCollector

logger = logging.getLogger(__name__)

# ── Collector instances (singletons) ──
_twitter_collector = TwitterCollector()
_instagram_collector = InstagramCollector()
_facebook_collector = FacebookCollector()

PLATFORM_COLLECTORS = {
    "twitter": _twitter_collector,
    "instagram": _instagram_collector,
    "facebook": _facebook_collector,
}


async def collect_data_for_project(project_id: str):
    """
    Main entry point — called as a background task.
    Collects data from all platforms selected in the project.
    """
    logger.info(f"Starting data collection for project {project_id}")

    async with async_session() as db:
        try:
            # ── 1. Load project ──
            result = await db.execute(
                select(Project).where(Project.id == project_id)
            )
            project = result.scalar_one_or_none()

            if not project:
                logger.error(f"Project {project_id} not found")
                return

            # ── 2. Update status to "collecting" ──
            project.status = ProjectStatus.COLLECTING.value
            await db.commit()

            keywords = project.keywords
            start_date = project.start_date
            end_date = project.end_date
            platforms = project.platforms

            logger.info(
                f"Project '{project.name}': "
                f"keywords={keywords}, platforms={platforms}, "
                f"timeframe={start_date} → {end_date}"
            )

            total_collected = 0

            # ── 3. Collect from each platform ──
            for platform in platforms:
                collector = PLATFORM_COLLECTORS.get(platform)
                if not collector:
                    logger.warning(f"No collector available for platform: {platform}")
                    continue

                try:
                    logger.info(f"Collecting from {platform}...")
                    posts = await collector.collect(
                        keywords=keywords,
                        start_date=start_date,
                        end_date=end_date,
                        max_results_per_keyword=100,
                    )

                    if not posts:
                        logger.info(f"{platform}: no posts collected")
                        continue

                    # ── 4. Deduplicate against existing data ──
                    new_posts = await _filter_existing(db, project_id, platform, posts)

                    # ── 5. Store in database ──
                    stored = await _store_posts(db, project_id, new_posts)
                    total_collected += stored

                    logger.info(
                        f"{platform}: {stored} new posts stored "
                        f"(filtered {len(posts) - len(new_posts)} duplicates)"
                    )

                except Exception as e:
                    logger.error(f"Error collecting from {platform}: {e}", exc_info=True)
                    continue

            # ── 6. Update project status ──
            project.status = ProjectStatus.COMPLETED.value
            project.updated_at = datetime.now(timezone.utc)
            await db.commit()

            logger.info(
                f"Data collection complete for project '{project.name}': "
                f"{total_collected} total posts stored"
            )

        except Exception as e:
            logger.error(f"Data collection failed for project {project_id}: {e}", exc_info=True)
            # Try to update status to failed
            try:
                result = await db.execute(
                    select(Project).where(Project.id == project_id)
                )
                project = result.scalar_one_or_none()
                if project:
                    project.status = ProjectStatus.FAILED.value
                    await db.commit()
            except Exception:
                pass


async def _filter_existing(
    db: AsyncSession,
    project_id: str,
    platform: str,
    posts: list[dict],
) -> list[dict]:
    """Remove posts that already exist in the database (by platform_post_id)."""
    if not posts:
        return []

    post_ids = [p.get("platform_post_id") for p in posts if p.get("platform_post_id")]

    result = await db.execute(
        select(CollectedData.platform_post_id).where(
            CollectedData.project_id == project_id,
            CollectedData.platform == platform,
            CollectedData.platform_post_id.in_(post_ids),
        )
    )
    existing_ids = set(row[0] for row in result.fetchall())

    return [
        p for p in posts
        if p.get("platform_post_id") not in existing_ids
    ]


async def _store_posts(
    db: AsyncSession,
    project_id: str,
    posts: list[dict],
) -> int:
    """Store normalized post dicts as CollectedData rows. Returns count stored."""
    if not posts:
        return 0

    for post_data in posts:
        data = CollectedData(
            project_id=project_id,
            platform=post_data.get("platform"),
            platform_post_id=post_data.get("platform_post_id"),
            text=post_data.get("text"),
            url=post_data.get("url"),
            media_urls=post_data.get("media_urls", []),
            post_type=post_data.get("post_type"),
            author_username=post_data.get("author_username"),
            author_display_name=post_data.get("author_display_name"),
            author_profile_url=post_data.get("author_profile_url"),
            author_followers=post_data.get("author_followers", 0),
            author_verified=post_data.get("author_verified", False),
            likes=post_data.get("likes", 0),
            comments_count=post_data.get("comments_count", 0),
            shares=post_data.get("shares", 0),
            views=post_data.get("views", 0),
            hashtags=post_data.get("hashtags", []),
            mentions=post_data.get("mentions", []),
            language=post_data.get("language"),
            matched_keyword=post_data.get("matched_keyword"),
            published_at=post_data.get("published_at"),
        )
        db.add(data)

    await db.commit()
    return len(posts)
