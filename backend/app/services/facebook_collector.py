"""
Facebook Collector
──────────────────
Uses the Apify platform to collect Facebook public page posts by keyword.

We use Apify's "Facebook Posts Scraper" actor because:
  - Facebook's Graph API only provides data for pages YOU own/manage
  - For public keyword monitoring, Apify scrapers are the practical option
  - Same Apify account used for Instagram (one token covers both)

Requirements:
    pip install apify-client
    Set APIFY_API_TOKEN in .env

Apify Actor:
    https://apify.com/apify/facebook-posts-scraper

Docs:
    https://docs.apify.com/api/v2
"""

import logging
import re
from datetime import datetime
from typing import Optional

from apify_client import ApifyClient

from app.config import settings

logger = logging.getLogger(__name__)


class FacebookCollector:
    """Collect Facebook posts matching keywords via Apify."""

    def __init__(self):
        if not settings.APIFY_API_TOKEN:
            logger.warning("APIFY_API_TOKEN not set — Facebook collection disabled")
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
        Collect Facebook posts matching given keywords.

        The Facebook Posts Scraper works by searching Facebook's public
        search interface for posts containing the keywords.

        Returns normalized dicts ready to create CollectedData objects.
        """
        if not self.client:
            logger.error("Apify client not initialized (missing API token)")
            return []

        all_posts = []

        for keyword in keywords:
            try:
                posts = self._scrape_keyword(keyword, start_date, end_date, max_results_per_keyword)
                all_posts.extend(posts)
                logger.info(f"Facebook: collected {len(posts)} posts for keyword '{keyword}'")
            except Exception as e:
                logger.error(f"Facebook: error collecting keyword '{keyword}': {e}")

        # Deduplicate by post ID / URL
        seen_ids = set()
        unique_posts = []
        for post in all_posts:
            pid = post.get("platform_post_id") or post.get("url", "")
            if pid and pid not in seen_ids:
                seen_ids.add(pid)
                unique_posts.append(post)

        logger.info(f"Facebook: total unique posts collected = {len(unique_posts)}")
        return unique_posts

    def _scrape_keyword(
        self,
        keyword: str,
        start_date: datetime,
        end_date: datetime,
        max_results: int,
    ) -> list[dict]:
        """Run an Apify actor to scrape Facebook posts by keyword search."""
        # Configure the actor run
        run_input = {
            "searchQueries": [keyword],
            "maxPosts": max_results,
            "maxPostDate": end_date.strftime("%Y-%m-%d") if end_date else None,
            "minPostDate": start_date.strftime("%Y-%m-%d") if start_date else None,
        }

        logger.info(f"Facebook: starting Apify actor for keyword '{keyword}'")

        # Run the actor and wait for it to finish
        run = self.client.actor(settings.APIFY_FACEBOOK_ACTOR).call(run_input=run_input)

        # Fetch results from the default dataset
        items = list(
            self.client.dataset(run["defaultDatasetId"]).iterate_items()
        )

        logger.info(f"Facebook: Apify returned {len(items)} raw items for '{keyword}'")

        # Normalize results
        results = []
        for item in items:
            try:
                published = self._parse_timestamp(item)

                # Date filtering (Apify may return items outside range)
                if published:
                    if start_date and published < start_date:
                        continue
                    if end_date and published > end_date:
                        continue

                text = item.get("text", "") or item.get("message", "") or ""

                normalized = {
                    "platform": "facebook",
                    "platform_post_id": str(
                        item.get("postId") or item.get("id") or item.get("url", "")
                    ),
                    "text": text,
                    "url": item.get("url") or item.get("postUrl"),
                    "media_urls": self._extract_media_urls(item),
                    "post_type": item.get("type", "post"),
                    "author_username": (
                        item.get("user", {}).get("name")
                        or item.get("pageName")
                        or item.get("userName")
                    ),
                    "author_display_name": (
                        item.get("user", {}).get("name")
                        or item.get("pageName")
                    ),
                    "author_profile_url": (
                        item.get("user", {}).get("url")
                        or item.get("pageUrl")
                    ),
                    "author_followers": (
                        item.get("user", {}).get("followersCount", 0)
                        or item.get("pageLikes", 0)
                        or 0
                    ),
                    "author_verified": (
                        item.get("user", {}).get("isVerified", False)
                    ),
                    "likes": (
                        item.get("likes", 0)
                        or item.get("likesCount", 0)
                        or item.get("reactionsCount", 0)
                        or 0
                    ),
                    "comments_count": (
                        item.get("comments", 0)
                        or item.get("commentsCount", 0)
                        or 0
                    ),
                    "shares": (
                        item.get("shares", 0)
                        or item.get("sharesCount", 0)
                        or 0
                    ),
                    "views": item.get("viewsCount", 0) or 0,
                    "hashtags": self._extract_hashtags(text),
                    "mentions": self._extract_mentions(text),
                    "language": item.get("lang"),
                    "matched_keyword": keyword,
                    "published_at": published,
                }
                results.append(normalized)
            except Exception as e:
                logger.warning(f"Facebook: failed to normalize item: {e}")
                continue

        return results

    @staticmethod
    def _parse_timestamp(item: dict) -> Optional[datetime]:
        """Try to extract a datetime from various possible fields."""
        for field in ["time", "timestamp", "date", "postedAt", "created_time"]:
            val = item.get(field)
            if val:
                if isinstance(val, (int, float)):
                    return datetime.utcfromtimestamp(val)
                if isinstance(val, str):
                    try:
                        return datetime.fromisoformat(val.replace("Z", "+00:00"))
                    except ValueError:
                        # Try other date formats
                        from dateutil import parser as dateparser
                        try:
                            return dateparser.parse(val)
                        except Exception:
                            continue
        return None

    @staticmethod
    def _extract_media_urls(item: dict) -> list[str]:
        """Extract media URLs from the item."""
        urls = []
        if item.get("imageUrl"):
            urls.append(item["imageUrl"])
        if item.get("videoUrl"):
            urls.append(item["videoUrl"])
        if item.get("media"):
            for media in item["media"]:
                if isinstance(media, str):
                    urls.append(media)
                elif isinstance(media, dict):
                    url = media.get("url") or media.get("src")
                    if url:
                        urls.append(url)
        return urls

    @staticmethod
    def _extract_hashtags(text: str) -> list[str]:
        """Extract #hashtags from text."""
        if not text:
            return []
        return list(set(re.findall(r"#(\w+)", text)))

    @staticmethod
    def _extract_mentions(text: str) -> list[str]:
        """Extract @mentions from text."""
        if not text:
            return []
        return list(set(re.findall(r"@([\w.]+)", text)))
