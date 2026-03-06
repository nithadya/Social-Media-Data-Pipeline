"""
Twitter / X Collector
─────────────────────
Uses the official Twitter API v2 via `tweepy` to search tweets
by keyword within a date range.

Requirements:
    pip install tweepy
    Set TWITTER_BEARER_TOKEN in .env

API Tier needed:
    Basic ($100/mo) → recent search (last 7 days)
    Pro ($5,000/mo) → full-archive search

Docs:
    https://developer.x.com/en/docs/twitter-api/tweets/search/introduction
    https://docs.tweepy.org/en/stable/
"""

import logging
from datetime import datetime
from typing import Optional

import tweepy

from app.config import settings

logger = logging.getLogger(__name__)


class TwitterCollector:
    """Collect tweets matching keywords within a timeframe."""

    def __init__(self):
        if not settings.TWITTER_BEARER_TOKEN:
            logger.warning("TWITTER_BEARER_TOKEN not set — Twitter collection disabled")
            self.client = None
        else:
            self.client = tweepy.Client(
                bearer_token=settings.TWITTER_BEARER_TOKEN,
                wait_on_rate_limit=True,
            )

    async def collect(
        self,
        keywords: list[str],
        start_date: datetime,
        end_date: datetime,
        max_results_per_keyword: int = 100,
    ) -> list[dict]:
        """
        Search for tweets matching any of the given keywords.

        Returns a list of normalized dicts ready to create CollectedData objects.
        """
        if not self.client:
            logger.error("Twitter client not initialized (missing bearer token)")
            return []

        all_posts = []

        for keyword in keywords:
            try:
                posts = self._search_keyword(keyword, start_date, end_date, max_results_per_keyword)
                all_posts.extend(posts)
                logger.info(f"Twitter: collected {len(posts)} tweets for keyword '{keyword}'")
            except Exception as e:
                logger.error(f"Twitter: error collecting keyword '{keyword}': {e}")

        # Deduplicate by tweet ID
        seen_ids = set()
        unique_posts = []
        for post in all_posts:
            if post["platform_post_id"] not in seen_ids:
                seen_ids.add(post["platform_post_id"])
                unique_posts.append(post)

        logger.info(f"Twitter: total unique tweets collected = {len(unique_posts)}")
        return unique_posts

    def _search_keyword(
        self,
        keyword: str,
        start_date: datetime,
        end_date: datetime,
        max_results: int,
    ) -> list[dict]:
        """Search Twitter for a single keyword and return normalized results."""
        # Build the query — exclude retweets for cleaner data
        query = f"{keyword} -is:retweet lang:en"

        # Twitter API v2 recent search (last 7 days only on Basic tier)
        # For full-archive, use client.search_all_tweets (Pro tier)
        tweets = tweepy.Paginator(
            self.client.search_recent_tweets,
            query=query,
            start_time=start_date.isoformat() if start_date else None,
            end_time=end_date.isoformat() if end_date else None,
            max_results=min(max_results, 100),  # API max per request = 100
            tweet_fields=[
                "created_at", "public_metrics", "entities",
                "lang", "source", "author_id", "conversation_id"
            ],
            user_fields=[
                "username", "name", "profile_image_url",
                "public_metrics", "verified"
            ],
            expansions=["author_id"],
        ).flatten(limit=max_results)

        # Build user lookup dict
        results = []
        users_by_id = {}

        # Process paginated results
        for response in tweepy.Paginator(
            self.client.search_recent_tweets,
            query=query,
            start_time=start_date.isoformat() if start_date else None,
            end_time=end_date.isoformat() if end_date else None,
            max_results=min(max_results, 100),
            tweet_fields=[
                "created_at", "public_metrics", "entities",
                "lang", "source", "author_id"
            ],
            user_fields=[
                "username", "name", "profile_image_url",
                "public_metrics", "verified"
            ],
            expansions=["author_id"],
        ):
            if not response.data:
                break

            # Map included users
            if response.includes and "users" in response.includes:
                for user in response.includes["users"]:
                    users_by_id[user.id] = user

            for tweet in response.data:
                user = users_by_id.get(tweet.author_id)
                metrics = tweet.public_metrics or {}

                # Extract hashtags
                hashtags = []
                mentions = []
                if tweet.entities:
                    hashtags = [
                        f"#{h['tag']}" for h in tweet.entities.get("hashtags", [])
                    ]
                    mentions = [
                        f"@{m['username']}" for m in tweet.entities.get("mentions", [])
                    ]

                normalized = {
                    "platform": "twitter",
                    "platform_post_id": str(tweet.id),
                    "text": tweet.text,
                    "url": f"https://x.com/i/web/status/{tweet.id}",
                    "media_urls": [],
                    "post_type": "tweet",
                    "author_username": user.username if user else None,
                    "author_display_name": user.name if user else None,
                    "author_profile_url": (
                        f"https://x.com/{user.username}" if user else None
                    ),
                    "author_followers": (
                        user.public_metrics.get("followers_count", 0) if user else 0
                    ),
                    "author_verified": getattr(user, "verified", False) if user else False,
                    "likes": metrics.get("like_count", 0),
                    "comments_count": metrics.get("reply_count", 0),
                    "shares": metrics.get("retweet_count", 0),
                    "views": metrics.get("impression_count", 0),
                    "hashtags": hashtags,
                    "mentions": mentions,
                    "language": tweet.lang,
                    "matched_keyword": keyword,
                    "published_at": tweet.created_at,
                }
                results.append(normalized)

            if len(results) >= max_results:
                break

        return results[:max_results]
