"""
Instagram Collector
───────────────────
Uses the Apify platform to collect Instagram posts by hashtag.

We use Apify's "Instagram Hashtag Scraper" actor because:
  - Instagram's official API requires Business account + Facebook Page link
  - Apify handles anti-bot measures and provides reliable results
  - Free tier gives $5/month credits (enough for MVP testing)

Requirements:
    pip install apify-client
    Set APIFY_API_TOKEN in .env

Apify Actor:
    https://apify.com/apify/instagram-hashtag-scraper

Docs:
    https://docs.apify.com/api/v2
    https://docs.apify.com/platform/integrations/api
"""

import logging
from datetime import datetime
from typing import Optional

from apify_client import ApifyClient

from app.config import settings

logger = logging.getLogger(__name__)


class InstagramCollector:
    """Collect Instagram posts matching hashtags via Apify."""

    def __init__(self):
        if not settings.APIFY_API_TOKEN:
            logger.warning("APIFY_API_TOKEN not set — Instagram collection disabled")
            self.client = None
        else:
            self.client = ApifyClient(settings.APIFY_API_TOKEN)

    async def collect(
        self,
        keywords: list[str],
        start_date: datetime,
        end_date: datetime,
        max_results_per_keyword: int = 50,
    ) -> list[dict]:
        """
        Collect Instagram posts for given keywords (used as hashtags).
        Each keyword is searched as a hashtag (e.g., "python" → #python).

        Returns normalized dicts ready to create CollectedData objects.
        """
        if not self.client:
            logger.error("Apify client not initialized (missing API token)")
            return []

        all_posts = []

        for keyword in keywords:
            try:
                posts = self._scrape_hashtag(keyword, start_date, end_date, max_results_per_keyword)
                all_posts.extend(posts)
                logger.info(f"Instagram: collected {len(posts)} posts for hashtag '#{keyword}'")
            except Exception as e:
                logger.error(f"Instagram: error collecting hashtag '#{keyword}': {e}")

        # Deduplicate by post ID
        seen_ids = set()
        unique_posts = []
        for post in all_posts:
            pid = post.get("platform_post_id")
            if pid and pid not in seen_ids:
                seen_ids.add(pid)
                unique_posts.append(post)

        logger.info(f"Instagram: total unique posts collected = {len(unique_posts)}")
        return unique_posts

    def _scrape_hashtag(
        self,
        keyword: str,
        start_date: datetime,
        end_date: datetime,
        max_results: int,
    ) -> list[dict]:
        """Run an Apify actor to scrape Instagram posts by hashtag."""
        # Clean the keyword — remove # if present
        hashtag = keyword.strip().lstrip("#").lower()

        # Configure the actor run
        run_input = {
            "hashtags": [hashtag],
            "resultsLimit": max_results,
            "resultsType": "posts",
            # Some actors support date filtering
            "searchType": "hashtag",
        }

        logger.info(f"Instagram: starting Apify actor for #{hashtag}")

        # Run the actor and wait for it to finish
        run = self.client.actor(settings.APIFY_INSTAGRAM_ACTOR).call(run_input=run_input)

        # Fetch results from the actor's default dataset
        items = list(
            self.client.dataset(run["defaultDatasetId"]).iterate_items()
        )

        logger.info(f"Instagram: Apify returned {len(items)} raw items for #{hashtag}")

        # Normalize results
        results = []
        for item in items:
            try:
                published = self._parse_timestamp(item)

                # Filter by date range
                if published:
                    if start_date and published < start_date:
                        continue
                    if end_date and published > end_date:
                        continue

                # Extract hashtags from caption
                caption = item.get("caption", "") or ""
                post_hashtags = [
                    f"#{tag.strip()}" for tag in caption.split("#")[1:]
                    if tag.strip()
                ]
                # Extract clean hashtag names
                post_hashtags = list(set(
                    f"#{word.split()[0]}" for tag in caption.split("#")[1:]
                    if (word := tag.strip())
                ))

                normalized = {
                    "platform": "instagram",
                    "platform_post_id": str(
                        item.get("id") or item.get("shortCode") or item.get("url", "")
                    ),
                    "text": caption,
                    "url": item.get("url") or (
                        f"https://www.instagram.com/p/{item.get('shortCode', '')}"
                        if item.get("shortCode") else None
                    ),
                    "media_urls": self._extract_media_urls(item),
                    "post_type": item.get("type", "post"),
                    "author_username": (
                        item.get("ownerUsername")
                        or (item.get("owner", {}) or {}).get("username")
                    ),
                    "author_display_name": (
                        item.get("ownerFullName")
                        or (item.get("owner", {}) or {}).get("fullName")
                    ),
                    "author_profile_url": (
                        f"https://www.instagram.com/{item.get('ownerUsername')}"
                        if item.get("ownerUsername") else None
                    ),
                    "author_followers": (
                        (item.get("owner", {}) or {}).get("followersCount", 0)
                    ),
                    "author_verified": (
                        (item.get("owner", {}) or {}).get("isVerified", False)
                    ),
                    "likes": item.get("likesCount", 0) or item.get("likes", 0) or 0,
                    "comments_count": (
                        item.get("commentsCount", 0) or item.get("comments", 0) or 0
                    ),
                    "shares": 0,  # Instagram doesn't expose shares publicly
                    "views": item.get("videoViewCount", 0) or 0,
                    "hashtags": post_hashtags,
                    "mentions": self._extract_mentions(caption),
                    "language": None,  # Not provided by Instagram
                    "matched_keyword": keyword,
                    "published_at": published,
                }
                results.append(normalized)
            except Exception as e:
                logger.warning(f"Instagram: failed to normalize item: {e}")
                continue

        return results

    @staticmethod
    def _parse_timestamp(item: dict) -> Optional[datetime]:
        """Try to extract a datetime from various possible fields."""
        for field in ["timestamp", "takenAtTimestamp", "taken_at_timestamp", "date"]:
            val = item.get(field)
            if val:
                if isinstance(val, (int, float)):
                    return datetime.utcfromtimestamp(val)
                if isinstance(val, str):
                    try:
                        return datetime.fromisoformat(val.replace("Z", "+00:00"))
                    except ValueError:
                        continue
        return None

    @staticmethod
    def _extract_media_urls(item: dict) -> list[str]:
        """Extract media URLs from the item."""
        urls = []
        if item.get("displayUrl"):
            urls.append(item["displayUrl"])
        if item.get("videoUrl"):
            urls.append(item["videoUrl"])
        if item.get("images"):
            for img in item["images"]:
                if isinstance(img, str):
                    urls.append(img)
                elif isinstance(img, dict) and img.get("url"):
                    urls.append(img["url"])
        return urls

    @staticmethod
    def _extract_mentions(text: str) -> list[str]:
        """Extract @mentions from text."""
        if not text:
            return []
        import re
        return list(set(re.findall(r"@([\w.]+)", text)))
