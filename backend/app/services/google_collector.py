import asyncio
import hashlib
import logging
from datetime import datetime

from apify_client import ApifyClient

from app.config import settings

logger = logging.getLogger(__name__)

ACTOR_ID = "apify/google-search-scraper"


def _parse_result(item: dict, keyword: str) -> dict:
    """Parse Apify Google Search result into CollectedData fields."""
    url = item.get("url", "")
    domain = ""
    if url:
        from urllib.parse import urlparse
        try:
            domain = urlparse(url).netloc
        except Exception:
            pass

    return {
        "platform": "google",
        "platform_post_id": hashlib.md5(url.encode()).hexdigest() if url else "",
        "content": item.get("description", ""),
        "url": url,
        "media_urls": [],
        "post_type": "search_result",
        "author_username": domain,
        "author_name": item.get("title", ""),
        "author_avatar": "",
        "likes": 0,
        "comments": 0,
        "shares": 0,
        "views": 0,
        "hashtags": [],
        "keyword_matched": keyword,
        "published_at": None,
    }


async def collect_google(
    keywords: list[str],
    start_date: datetime,
    end_date: datetime,
    max_pages: int = 1,
) -> list[dict]:
    """Collect Google Search results for each keyword via Apify."""
    all_results = []

    for keyword in keywords:
        query = f"{keyword} after:{start_date.strftime('%Y-%m-%d')} before:{end_date.strftime('%Y-%m-%d')}"
        run_input = {
            "queries": query,
            "maxPagesPerQuery": max_pages,
            "resultsPerPage": 10,
            "languageCode": "en",
            "mobileResults": False,
        }

        def _run(inp=run_input):
            client = ApifyClient(token=settings.APIFY_API_TOKEN)
            run = client.actor(ACTOR_ID).call(run_input=inp)
            return list(client.dataset(run["defaultDatasetId"]).iterate_items())

        try:
            items = await asyncio.to_thread(_run)
            for item in items:
                organic = item.get("organicResults", [])
                for result in organic:
                    parsed = _parse_result(result, keyword)
                    all_results.append(parsed)
            logger.info(f"Google: collected results for '{keyword}'")
        except Exception as e:
            logger.error(f"Google collection failed for '{keyword}': {e}")

    return all_results
