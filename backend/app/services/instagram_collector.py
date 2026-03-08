import asyncio
import logging
from datetime import datetime, timezone

from apify_client import ApifyClient

from app.config import settings

logger = logging.getLogger(__name__)

ACTOR_ID = "apify/instagram-hashtag-scraper"


def _parse_post(item: dict, keyword: str) -> dict:
    """Parse Apify instagram output into CollectedData fields."""
    published_at = None
    ts = item.get("timestamp")
    if ts:
        try:
            published_at = datetime.fromisoformat(ts.replace("Z", "+00:00"))
        except (ValueError, AttributeError):
            pass

    media = []
    if item.get("displayUrl"):
        media.append(item["displayUrl"])
    for child in item.get("childPosts", []):
        if child.get("displayUrl"):
            media.append(child["displayUrl"])

    return {
        "platform": "instagram",
        "platform_post_id": item.get("id") or item.get("shortCode", ""),
        "content": item.get("caption", ""),
        "url": item.get("url", ""),
        "media_urls": media,
        "post_type": item.get("type", "post"),
        "author_username": item.get("ownerUsername", ""),
        "author_name": item.get("ownerFullName", ""),
        "author_avatar": "",
        "likes": item.get("likesCount", 0) or 0,
        "comments": item.get("commentsCount", 0) or 0,
        "shares": 0,
        "views": item.get("videoViewCount", 0) or 0,
        "hashtags": item.get("hashtags", []) or [],
        "keyword_matched": keyword,
        "published_at": published_at,
    }


async def collect_instagram(
    keywords: list[str],
    start_date: datetime,
    end_date: datetime,
    results_limit: int = 50,
) -> list[dict]:
    """Collect Instagram posts for each keyword via Apify hashtag scraper."""
    all_results = []

    for keyword in keywords:
        tag = keyword.replace("#", "").replace(" ", "").lower()
        run_input = {
            "hashtags": [tag],
            "resultsLimit": results_limit,
            "resultsType": "recent",
        }

        def _run(inp=run_input):
            client = ApifyClient(token=settings.APIFY_API_TOKEN)
            run = client.actor(ACTOR_ID).call(run_input=inp)
            return list(client.dataset(run["defaultDatasetId"]).iterate_items())

        try:
            items = await asyncio.to_thread(_run)
            for item in items:
                parsed = _parse_post(item, keyword)
                # Filter by date range
                if parsed["published_at"]:
                    if parsed["published_at"] < start_date or parsed["published_at"] > end_date:
                        continue
                all_results.append(parsed)
            logger.info(f"Instagram: collected {len(items)} posts for '#{tag}'")
        except Exception as e:
            logger.error(f"Instagram collection failed for '#{tag}': {e}")

    return all_results
