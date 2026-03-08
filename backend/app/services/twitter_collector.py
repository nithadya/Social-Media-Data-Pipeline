import asyncio
import logging
from datetime import datetime, timezone

from apify_client import ApifyClient

from app.config import settings
from app.models.collected_data import CollectedData

logger = logging.getLogger(__name__)

ACTOR_ID = "apify/twitter-scraper"


def _build_search_term(keyword: str, start_date: datetime, end_date: datetime) -> str:
    """Build Twitter search query with date operators."""
    since = start_date.strftime("%Y-%m-%d")
    until = end_date.strftime("%Y-%m-%d")
    return f"{keyword} since:{since} until:{until}"


def _parse_tweet(item: dict, keyword: str) -> dict:
    """Parse Apify twitter-scraper output into CollectedData fields."""
    author = item.get("author", {})
    created = item.get("createdAt")
    published_at = None
    if created:
        try:
            published_at = datetime.fromisoformat(created.replace("Z", "+00:00"))
        except (ValueError, AttributeError):
            pass

    return {
        "platform": "twitter",
        "platform_post_id": str(item.get("id", "")),
        "content": item.get("text", ""),
        "url": item.get("url", ""),
        "media_urls": [m.get("url", "") for m in item.get("media", []) if m.get("url")],
        "post_type": "retweet" if item.get("isRetweet") else "tweet",
        "author_username": author.get("userName", ""),
        "author_name": author.get("name", ""),
        "author_avatar": author.get("profilePicture", ""),
        "likes": item.get("likeCount", 0) or 0,
        "comments": item.get("replyCount", 0) or 0,
        "shares": item.get("retweetCount", 0) or 0,
        "views": item.get("viewCount", 0) or 0,
        "hashtags": item.get("hashtags", []) or [],
        "keyword_matched": keyword,
        "published_at": published_at,
    }


async def collect_twitter(
    keywords: list[str],
    start_date: datetime,
    end_date: datetime,
    max_tweets_per_keyword: int = 50,
) -> list[dict]:
    """Collect tweets for each keyword via Apify twitter-scraper."""
    all_results = []

    for keyword in keywords:
        search_term = _build_search_term(keyword, start_date, end_date)
        run_input = {
            "searchTerms": [search_term],
            "searchMode": "live",
            "maxTweets": max_tweets_per_keyword,
            "addUserInfo": True,
            "scrapeTweetReplies": False,
        }

        def _run(inp=run_input):
            client = ApifyClient(token=settings.APIFY_API_TOKEN)
            run = client.actor(ACTOR_ID).call(run_input=inp)
            return list(client.dataset(run["defaultDatasetId"]).iterate_items())

        try:
            items = await asyncio.to_thread(_run)
            for item in items:
                parsed = _parse_tweet(item, keyword)
                all_results.append(parsed)
            logger.info(f"Twitter: collected {len(items)} tweets for '{keyword}'")
        except Exception as e:
            logger.error(f"Twitter collection failed for '{keyword}': {e}")

    return all_results
