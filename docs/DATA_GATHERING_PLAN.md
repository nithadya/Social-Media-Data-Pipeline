# TalkWatch MVP — Complete Data Gathering Plan & Strategy

> **Version:** 2.0  
> **Date:** March 6, 2026  
> **Scope:** Twitter/X, Instagram, Web Browsing  
> **Backend:** Python + FastAPI  
> **Database:** SQLite (MVP) → PostgreSQL (Production)

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Platform 1: Twitter / X](#2-platform-1-twitter--x)
   - 2.1 [All Available Options](#21-all-available-options)
   - 2.2 [Recommended Option: Apify Twitter Scraper](#22-recommended-option-apify-twitter-scraper)
   - 2.3 [Alternative: Official API v2 (Paid)](#23-alternative-official-api-v2-paid)
   - 2.4 [Alternative: SocialData.tools](#24-alternative-socialdatatools)
   - 2.5 [Alternative: RapidAPI Twitter APIs](#25-alternative-rapidapi-twitter-apis)
   - 2.6 [Twitter Data Points Available](#26-twitter-data-points-available)
   - 2.7 [Twitter Implementation Plan](#27-twitter-implementation-plan)
   - 2.8 [Twitter Rate Limits & Quotas](#28-twitter-rate-limits--quotas)
3. [Platform 2: Instagram](#3-platform-2-instagram)
   - 3.1 [All Available Options](#31-all-available-options)
   - 3.2 [Recommended Option: Apify Instagram Scraper](#32-recommended-option-apify-instagram-hashtag-scraper)
   - 3.3 [Alternative: Official Instagram Graph API](#33-alternative-official-instagram-graph-api)
   - 3.4 [Alternative: Instaloader](#34-alternative-instaloader-python-library)
   - 3.5 [Alternative: RapidAPI Instagram APIs](#35-alternative-rapidapi-instagram-apis)
   - 3.6 [Instagram Data Points Available](#36-instagram-data-points-available)
   - 3.7 [Instagram Implementation Plan](#37-instagram-implementation-plan)
   - 3.8 [Instagram Rate Limits & Quotas](#38-instagram-rate-limits--quotas)
4. [Platform 3: Web Browsing](#4-platform-3-web-browsing)
   - 4.1 [Understanding "Web Browsing" Data](#41-understanding-web-browsing-data)
   - 4.2 [All Available Options — Search Engines](#42-all-available-options--search-engines)
   - 4.3 [All Available Options — News APIs](#43-all-available-options--news-apis)
   - 4.4 [All Available Options — Content Extraction](#44-all-available-options--content-extraction)
   - 4.5 [Recommended Stack: DuckDuckGo + Google CSE + NewsAPI + Trafilatura](#45-recommended-stack)
   - 4.6 [Web Data Points Available](#46-web-data-points-available)
   - 4.7 [Web Implementation Plan](#47-web-implementation-plan)
   - 4.8 [Web Rate Limits & Quotas](#48-web-rate-limits--quotas)
5. [Unified Data Schema](#5-unified-data-schema)
6. [Data Collection Pipeline](#6-data-collection-pipeline)
7. [API Keys Setup Guide](#7-api-keys-setup-guide)
8. [Cost Analysis](#8-cost-analysis)
9. [Risk Assessment & Fallback Strategy](#9-risk-assessment--fallback-strategy)
10. [Data Quality & Deduplication](#10-data-quality--deduplication)
11. [Scaling Plan](#11-scaling-plan)
12. [Legal & Compliance](#12-legal--compliance)
13. [Implementation Timeline](#13-implementation-timeline)
14. [Appendix: All Links & Resources](#14-appendix-all-links--resources)

---

## 1. Executive Summary

### What We Need

The client requires a **small MVP** that collects social media and web data based on:

- **Keywords** (multiple, user-defined)
- **Timeframe** (exact start/end dates)
- **Platforms** (Twitter/X, Instagram, Web Browsing — user selects which)

The system must automatically collect and store all relevant data after a user creates a project.

### Recommended Strategy

| Platform         | Method                                         | Cost                   | API Key Required   |
| ---------------- | ---------------------------------------------- | ---------------------- | ------------------ |
| **Twitter / X**  | Apify Twitter Scraper                          | $0 (free tier)         | Apify token (free) |
| **Instagram**    | Apify Instagram Hashtag Scraper                | $0 (free tier)         | Same Apify token   |
| **Web Browsing** | DuckDuckGo (search) + Trafilatura (extraction) | $0                     | None               |
| **Web (bonus)**  | Google Custom Search + NewsAPI.org             | $0 (free tiers)        | Free API keys      |
| **TOTAL**        |                                                | **$0 for MVP testing** |                    |

### Why This Stack

- **Zero upfront cost** — all free tiers or open-source libraries
- **Single Apify account** covers both Twitter and Instagram
- **DuckDuckGo + Trafilatura** cover web browsing with zero API keys
- **Google + NewsAPI** are optional extras for better coverage (both have free tiers)
- **All data normalized** into one unified schema in the database
- Can upgrade to paid tiers when client approves the full project

---

## 2. Platform 1: Twitter / X

### 2.1 All Available Options

| #   | Option                              | How It Works                                     | Monthly Cost                    | API Key                   | Reliability     | Legal Risk                 | Timeframe Filter                 | Setup Time |
| --- | ----------------------------------- | ------------------------------------------------ | ------------------------------- | ------------------------- | --------------- | -------------------------- | -------------------------------- | ---------- |
| 1   | **Apify Twitter Scraper**           | Managed cloud scraper via Apify platform         | $0 (free: $5 credits/mo) to $49 | Apify token (free signup) | ⭐⭐⭐⭐ Good   | ⚠️ Low-Medium (scraping X) | ✅ Yes (filter after)            | 15 min     |
| 2   | **Twitter Official API v2 (Basic)** | Official REST API via Bearer Token               | **$100/mo**                     | Twitter Bearer Token      | ⭐⭐⭐⭐⭐ Best | ✅ None (official)         | ✅ Yes (`start_time`/`end_time`) | 30 min     |
| 3   | **Twitter Official API v2 (Pro)**   | Official REST API, full archive                  | **$5,000/mo**                   | Twitter Bearer Token      | ⭐⭐⭐⭐⭐ Best | ✅ None                    | ✅ Yes (full history)            | 30 min     |
| 4   | **SocialData.tools**                | Unofficial Twitter data API                      | ~$3.50 per 1,000 tweets         | SocialData API key        | ⭐⭐⭐⭐ Good   | ⚠️ Medium (unofficial)     | ✅ Yes                           | 15 min     |
| 5   | **RapidAPI Twitter APIs**           | Third-party API wrappers on RapidAPI marketplace | $0–$30/mo                       | RapidAPI key              | ⭐⭐⭐ Variable | ⚠️ Medium                  | ✅ Varies                        | 20 min     |
| 6   | **Bright Data Twitter Dataset**     | Pre-collected or on-demand datasets              | $500+/mo                        | Bright Data account       | ⭐⭐⭐⭐⭐ Best | ⚠️ Medium                  | ✅ Yes                           | 1 hour     |
| 7   | **Phantombuster Twitter**           | Automation + extraction tool                     | $69–$439/mo                     | Phantombuster account     | ⭐⭐⭐ Good     | ⚠️ Medium                  | ✅ Limited                       | 30 min     |
| 8   | **Selenium/Playwright self-scrape** | Build your own scraper                           | $0 (dev time)                   | None                      | ⭐ Poor         | ⚠️ High                    | ✅ Manual                        | 2-5 days   |
| 9   | **snscrape** (Python lib)           | Open-source Twitter scraper                      | $0                              | None                      | ⭐⭐ Broken     | ⚠️ High                    | ✅ Yes                           | 1 hour     |
| 10  | **Nitter RSS feeds**                | Open-source Twitter frontend                     | $0                              | None                      | ⭐ Dead         | ⚠️ High                    | ❌ No                            | N/A        |

### 2.2 Recommended Option: Apify Twitter Scraper

**Why this is the best option for MVP:**

- **$0 cost** with free tier ($5 platform credits included monthly)
- **Same Apify account** used for Instagram (one token, two platforms)
- **No Twitter developer account** needed
- **Managed infrastructure** — Apify handles proxy rotation, anti-bot, retries
- **Structured JSON output** — easy to parse and normalize
- **Scheduled runs** available via Apify Scheduler

#### Apify Twitter Scraper Details

| Detail             | Info                                           |
| ------------------ | ---------------------------------------------- |
| **Actor Name**     | Twitter Scraper                                |
| **Actor URL**      | https://apify.com/apify/twitter-scraper        |
| **Actor ID**       | `apify/twitter-scraper`                        |
| **Apify Signup**   | https://apify.com/sign-up                      |
| **API Token Page** | https://console.apify.com/account/integrations |
| **SDK (Python)**   | https://github.com/apify/apify-client-python   |
| **SDK Install**    | `pip install apify-client`                     |
| **Pricing**        | https://apify.com/pricing                      |

#### Search Capabilities

| Search Type          | How                        | Example Input                                           |
| -------------------- | -------------------------- | ------------------------------------------------------- |
| **By keyword**       | `searchTerms` parameter    | `["artificial intelligence", "machine learning"]`       |
| **By hashtag**       | Same parameter with #      | `["#AI", "#machinelearning"]`                           |
| **By user timeline** | `twitterHandles` parameter | `["@elonmusk", "@OpenAI"]`                              |
| **By URL**           | `urls` parameter           | Direct tweet URLs                                       |
| **Search mode**      | `searchMode` parameter     | `"live"` (recent), `"top"` (popular), `"user"` (people) |

#### Actor Input Configuration

```json
{
  "searchTerms": ["artificial intelligence", "machine learning"],
  "searchMode": "live",
  "maxTweets": 100,
  "addUserInfo": true,
  "scrapeTweetReplies": false,
  "includeUnavailableUsers": false
}
```

#### Actor Output Fields

| Field                                         | Type    | Description                                    |
| --------------------------------------------- | ------- | ---------------------------------------------- |
| `id`                                          | string  | Tweet ID                                       |
| `url`                                         | string  | Full tweet URL (https://x.com/user/status/id)  |
| `text`                                        | string  | Full tweet text (including expanded)           |
| `retweetCount`                                | integer | Number of retweets                             |
| `likeCount`                                   | integer | Number of likes                                |
| `replyCount`                                  | integer | Number of replies                              |
| `viewCount`                                   | integer | Number of views (impressions)                  |
| `bookmarkCount`                               | integer | Number of bookmarks                            |
| `quoteCount`                                  | integer | Number of quote tweets                         |
| `createdAt`                                   | string  | ISO 8601 datetime (`2026-03-05T14:30:00.000Z`) |
| `lang`                                        | string  | Language code (`en`, `es`, `fr`, etc.)         |
| `hashtags`                                    | array   | List of hashtags used (`["AI", "tech"]`)       |
| `mentionedUsers`                              | array   | List of @mentioned users                       |
| `isRetweet`                                   | boolean | Whether this is a retweet                      |
| `isReply`                                     | boolean | Whether this is a reply                        |
| `isQuote`                                     | boolean | Whether this is a quote tweet                  |
| `conversationId`                              | string  | ID of the conversation thread                  |
| `inReplyToId`                                 | string  | ID of the tweet being replied to               |
| `media`                                       | array   | Attached images/videos (URLs, types)           |
| `place`                                       | object  | Location data if available                     |
| **Author fields (when `addUserInfo: true`):** |         |                                                |
| `author.userName`                             | string  | Username (handle)                              |
| `author.name`                                 | string  | Display name                                   |
| `author.followers`                            | integer | Follower count                                 |
| `author.following`                            | integer | Following count                                |
| `author.profileImageUrl`                      | string  | Avatar URL                                     |
| `author.isVerified`                           | boolean | Verified/blue checkmark                        |
| `author.isBlueVerified`                       | boolean | Blue subscription verified                     |
| `author.description`                          | string  | Bio text                                       |
| `author.location`                             | string  | Profile location                               |
| `author.statusesCount`                        | integer | Total tweets by user                           |

#### Python Implementation

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")

run_input = {
    "searchTerms": ["electric vehicles"],
    "searchMode": "live",
    "maxTweets": 50,
    "addUserInfo": True,
    "scrapeTweetReplies": False,
}

# Run the actor and wait for completion
run = client.actor("apify/twitter-scraper").call(run_input=run_input)

# Fetch results
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(f"Tweet: {item['text'][:100]}")
    print(f"Author: @{item['author']['userName']}")
    print(f"Likes: {item['likeCount']}, Retweets: {item['retweetCount']}")
    print(f"Date: {item['createdAt']}")
    print("---")
```

#### Cost Estimation (Apify Free Tier)

| Metric                      | Free Tier Limit   |
| --------------------------- | ----------------- |
| Platform credits            | $5/month          |
| Typical cost per 100 tweets | ~$0.10–$0.50      |
| Estimated tweets per month  | ~500–2,500 tweets |
| Actor compute units per run | ~0.01–0.05 CU     |
| Storage                     | 5 GB/month        |
| Scheduled runs              | Unlimited         |

---

### 2.3 Alternative: Official API v2 (Paid)

Use this if the client is willing to pay $100/month for the most reliable option.

| Detail                   | Info                                          |
| ------------------------ | --------------------------------------------- |
| **Developer Portal**     | https://developer.x.com/en/portal/dashboard   |
| **API v2 Documentation** | https://developer.x.com/en/docs/twitter-api   |
| **Pricing**              | https://developer.x.com/en/portal/products    |
| **Python Library**       | `tweepy` — https://docs.tweepy.org/en/stable/ |
| **Install**              | `pip install tweepy`                          |

#### Pricing Tiers

| Tier       | Monthly Cost | Read Tweets/mo    | Search             | History  |
| ---------- | ------------ | ----------------- | ------------------ | -------- |
| Free       | $0           | ❌ 0 (write only) | ❌ No              | ❌ No    |
| Basic      | $100         | 10,000            | ✅ Recent (7 days) | 7 days   |
| Pro        | $5,000       | 1,000,000         | ✅ Full archive    | All time |
| Enterprise | $42,000+     | Unlimited         | ✅ Full firehose   | All time |

#### Key Endpoints

| Endpoint                             | What It Does                              | Tier Required |
| ------------------------------------ | ----------------------------------------- | ------------- |
| `GET /2/tweets/search/recent`        | Search tweets from last 7 days by keyword | Basic ($100)  |
| `GET /2/tweets/search/all`           | Search ALL tweets ever (full archive)     | Pro ($5,000)  |
| `GET /2/tweets/counts/recent`        | Count matching tweets (7 days)            | Basic ($100)  |
| `GET /2/tweets/:id`                  | Get a specific tweet by ID                | Basic ($100)  |
| `GET /2/users/:id/tweets`            | Get tweets from a specific user           | Basic ($100)  |
| `GET /2/users/by/username/:username` | Look up user by username                  | Basic ($100)  |

#### Rate Limits (Basic Tier)

| Endpoint     | Per 15 min   | Per App |
| ------------ | ------------ | ------- |
| Tweet search | 60 requests  | 60      |
| Tweet lookup | 300 requests | 300     |
| User lookup  | 300 requests | 300     |
| Tweet counts | 300 requests | 300     |

#### Query Building

Twitter search supports powerful query operators:

| Operator     | Example                    | Description                   |
| ------------ | -------------------------- | ----------------------------- |
| Keyword      | `electric vehicles`        | Posts containing these words  |
| Exact phrase | `"electric vehicles"`      | Posts containing exact phrase |
| Hashtag      | `#EV`                      | Posts with this hashtag       |
| From user    | `from:elonmusk`            | Posts by this user            |
| Mention      | `@Tesla`                   | Posts mentioning this user    |
| Exclude      | `-is:retweet`              | Exclude retweets              |
| Language     | `lang:en`                  | English tweets only           |
| Has media    | `has:images`               | Only posts with images        |
| Has links    | `has:links`                | Only posts with links         |
| Min likes    | `min_retweets:100`         | Min 100 retweets              |
| AND          | `AI AND robotics`          | Both terms                    |
| OR           | `AI OR "machine learning"` | Either term                   |

#### Tweepy Implementation

```python
import tweepy

client = tweepy.Client(bearer_token="YOUR_BEARER_TOKEN")

# Search recent tweets (last 7 days)
response = client.search_recent_tweets(
    query='electric vehicles -is:retweet lang:en',
    start_time="2026-03-01T00:00:00Z",
    end_time="2026-03-06T23:59:59Z",
    max_results=100,
    tweet_fields=["created_at", "public_metrics", "lang", "entities", "geo"],
    user_fields=["username", "name", "profile_image_url", "public_metrics", "verified"],
    expansions=["author_id"],
)

# Process results
users = {u.id: u for u in (response.includes.get("users") or [])}

for tweet in response.data:
    author = users.get(tweet.author_id)
    print(f"@{author.username}: {tweet.text[:100]}")
    print(f"Likes: {tweet.public_metrics['like_count']}")
```

---

### 2.4 Alternative: SocialData.tools

| Detail       | Info                                   |
| ------------ | -------------------------------------- |
| **Website**  | https://socialdata.tools/              |
| **API Docs** | https://socialdata.tools/documentation |
| **Pricing**  | Pay-per-use: ~$0.0035 per tweet        |
| **Signup**   | https://socialdata.tools/signup        |

**Pros:** No rate limits like official API, fast, cheap per-tweet pricing  
**Cons:** Unofficial, could break if X changes things

#### How It Works

```python
import httpx

async def search_socialdata(keyword: str, max_results: int = 50):
    headers = {"Authorization": "Bearer YOUR_SOCIALDATA_KEY"}
    params = {
        "query": keyword,
        "type": "Latest",
    }
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://api.socialdata.tools/twitter/search",
            headers=headers,
            params=params,
        )
        return response.json()
```

---

### 2.5 Alternative: RapidAPI Twitter APIs

| API Name                     | RapidAPI Link                       | Free Tier | Paid    |
| ---------------------------- | ----------------------------------- | --------- | ------- |
| Twitter API v2 (by RapidAPI) | https://rapidapi.com/search/twitter | 50 req/mo | $10+/mo |
| Twitter Scraper API          | Search RapidAPI                     | Varies    | Varies  |
| Twitter Search API           | Search RapidAPI                     | Varies    | Varies  |

> ⚠️ Quality varies significantly. Check ratings and recent reviews before using.

---

### 2.6 Twitter Data Points Available

Every tweet we collect contains these data points:

| Category       | Data Point                                | Available Via Apify | Available Via Official API |
| -------------- | ----------------------------------------- | ------------------- | -------------------------- |
| **Content**    | Full tweet text                           | ✅                  | ✅                         |
|                | Media URLs (images/videos)                | ✅                  | ✅                         |
|                | Tweet URL                                 | ✅                  | ✅                         |
|                | Tweet type (original/retweet/reply/quote) | ✅                  | ✅                         |
|                | Language                                  | ✅                  | ✅                         |
|                | Hashtags list                             | ✅                  | ✅                         |
|                | @Mentions list                            | ✅                  | ✅                         |
|                | Embedded URLs                             | ✅                  | ✅                         |
| **Engagement** | Like count                                | ✅                  | ✅                         |
|                | Retweet count                             | ✅                  | ✅                         |
|                | Reply count                               | ✅                  | ✅                         |
|                | View/impression count                     | ✅                  | ✅ (Pro+)                  |
|                | Quote count                               | ✅                  | ✅                         |
|                | Bookmark count                            | ✅                  | ❌                         |
| **Author**     | Username (handle)                         | ✅                  | ✅                         |
|                | Display name                              | ✅                  | ✅                         |
|                | Follower count                            | ✅                  | ✅                         |
|                | Following count                           | ✅                  | ✅                         |
|                | Verified status                           | ✅                  | ✅                         |
|                | Profile image URL                         | ✅                  | ✅                         |
|                | Bio text                                  | ✅                  | ✅                         |
|                | Location (profile)                        | ✅                  | ✅                         |
|                | Total tweets count                        | ✅                  | ✅                         |
| **Metadata**   | Tweet ID                                  | ✅                  | ✅                         |
|                | Created timestamp                         | ✅                  | ✅                         |
|                | Conversation ID                           | ✅                  | ✅                         |
|                | In reply to tweet ID                      | ✅                  | ✅                         |
|                | Geo/place data                            | ✅                  | ✅                         |
|                | Source app label                          | ❌                  | ✅                         |

---

### 2.7 Twitter Implementation Plan

```
Step 1: Configure Apify token in .env
Step 2: TwitterCollector class calls Apify actor
Step 3: Keywords → searchTerms parameter
Step 4: Receive JSON results from Apify dataset
Step 5: Normalize to unified schema
Step 6: Filter by user's specified date range
Step 7: Deduplicate by tweet ID
Step 8: Store in database
```

#### Flow Diagram

```
User Keywords: ["AI", "machine learning"]
User Timeframe: 2026-03-01 → 2026-03-06
        │
        ▼
┌─────────────────────────────────────────────┐
│  APIFY TWITTER SCRAPER ACTOR                │
│                                              │
│  Input:                                      │
│    searchTerms: ["AI", "machine learning"]   │
│    searchMode: "live"                        │
│    maxTweets: 100                            │
│    addUserInfo: true                         │
│                                              │
│  What happens internally:                    │
│    1. Apify launches headless browser        │
│    2. Navigates to X.com search              │
│    3. Enters each keyword                    │
│    4. Scrolls through results                │
│    5. Extracts tweet data from DOM/API       │
│    6. Handles anti-bot/rate limits           │
│    7. Stores results in Apify Dataset        │
│                                              │
│  Output: JSON array of tweet objects         │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│  NORMALIZATION                               │
│                                              │
│  For each tweet:                             │
│    - Map Apify fields → unified schema       │
│    - Parse createdAt → datetime              │
│    - Extract hashtags, mentions              │
│    - Calculate engagement metrics            │
│    - Check: is createdAt within timeframe?   │
│      NO → discard                            │
│      YES → keep                              │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│  DEDUPLICATION                               │
│                                              │
│  Check: Does tweet ID already exist in DB?   │
│    YES → skip (already collected)            │
│    NO → insert into collected_data table     │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
           ┌──────────────┐
           │   DATABASE   │
           │   (SQLite)   │
           └──────────────┘
```

---

### 2.8 Twitter Rate Limits & Quotas

#### Apify Free Tier Limits

| Resource        | Limit             | Impact                               |
| --------------- | ----------------- | ------------------------------------ |
| Monthly credits | $5 worth          | ~500-2,500 tweets/month              |
| Concurrent runs | 1                 | Must wait for previous run to finish |
| Memory per run  | 128 MB            | Enough for 500-tweet runs            |
| Dataset storage | 5 GB/month        | ~100,000+ tweet records              |
| Retention       | 7 days (datasets) | Download or export before expiry     |
| Scheduled runs  | Unlimited         | Can automate daily collection        |

#### Handling Rate Limits

```python
# Built into our collector:
# 1. Apify handles X.com rate limits internally
# 2. We add retry logic for Apify API calls
# 3. We batch keywords to minimize actor runs
# 4. We cache results to avoid re-collecting

import asyncio
from apify_client import ApifyClient

MAX_RETRIES = 3
RETRY_DELAY = 60  # seconds

async def collect_with_retry(client, actor_id, run_input):
    for attempt in range(MAX_RETRIES):
        try:
            run = client.actor(actor_id).call(
                run_input=run_input,
                timeout_secs=300,  # 5 min timeout
            )
            return run
        except Exception as e:
            if attempt < MAX_RETRIES - 1:
                await asyncio.sleep(RETRY_DELAY * (attempt + 1))
            else:
                raise
```

---

## 3. Platform 2: Instagram

### 3.1 All Available Options

| #   | Option                              | How It Works                                | Monthly Cost                    | API Key                           | Reliability     | Legal Risk                 | Hashtag Search                 | Setup Time |
| --- | ----------------------------------- | ------------------------------------------- | ------------------------------- | --------------------------------- | --------------- | -------------------------- | ------------------------------ | ---------- |
| 1   | **Apify Instagram Hashtag Scraper** | Managed cloud scraper                       | $0 (free: $5 credits/mo) to $49 | Apify token (free)                | ⭐⭐⭐⭐ Good   | ⚠️ Low-Medium              | ✅ Yes                         | 15 min     |
| 2   | **Apify Instagram Scraper** (full)  | Full IG scraper (profiles, posts, comments) | $0–$49                          | Same Apify token                  | ⭐⭐⭐⭐ Good   | ⚠️ Low-Medium              | ✅ Yes                         | 15 min     |
| 3   | **Official Instagram Graph API**    | Meta's official API via Business Suite      | $0                              | Meta App ID + Secret              | ⭐⭐⭐⭐⭐ Best | ✅ None                    | ⚠️ Limited (own accounts only) | 1-2 hours  |
| 4   | **Instaloader** (Python library)    | Open-source Python scraper                  | $0                              | None (but needs IG account login) | ⭐⭐ Risky      | ⚠️ High (account ban risk) | ✅ Yes                         | 30 min     |
| 5   | **RapidAPI Instagram APIs**         | Third-party API wrappers                    | $0–$30/mo                       | RapidAPI key                      | ⭐⭐⭐ Variable | ⚠️ Medium                  | ✅ Varies                      | 20 min     |
| 6   | **Bright Data Instagram Dataset**   | Pre-collected datasets                      | $500+/mo                        | Bright Data account               | ⭐⭐⭐⭐⭐ Best | ⚠️ Medium                  | ✅ Yes                         | 1 hour     |
| 7   | **Phantombuster Instagram**         | Automation tool                             | $69–$439/mo                     | Phantombuster account             | ⭐⭐⭐ Good     | ⚠️ Medium                  | ✅ Yes                         | 30 min     |
| 8   | **Selenium/Playwright self-scrape** | Build your own IG scraper                   | $0 (dev time)                   | IG account login                  | ⭐ Poor         | ⚠️ Very High               | ✅ Manual                      | 3-7 days   |

### 3.2 Recommended Option: Apify Instagram Hashtag Scraper

**Why:**

- **$0 cost** with free tier
- **Same Apify token** as Twitter scraper (one account, two platforms)
- **No Instagram login** needed
- **Hashtag search** maps perfectly to keyword monitoring
- **Structured JSON output**

#### Apify Instagram Actor Details

| Detail                | Info                                                                         |
| --------------------- | ---------------------------------------------------------------------------- |
| **Actor Name**        | Instagram Hashtag Scraper                                                    |
| **Actor URL**         | https://apify.com/apify/instagram-hashtag-scraper                            |
| **Actor ID**          | `apify/instagram-hashtag-scraper`                                            |
| **Alternative Actor** | Instagram Scraper (more features): https://apify.com/apify/instagram-scraper |
| **Comment Scraper**   | https://apify.com/apify/instagram-comment-scraper                            |
| **Profile Scraper**   | https://apify.com/apify/instagram-profile-scraper                            |

#### How Keywords Map to Hashtags

```
User keyword: "artificial intelligence"
    ↓
Converted to: #artificialintelligence
    ↓
Apify searches Instagram for posts with this hashtag

User keyword: "machine learning"
    ↓
Converted to: #machinelearning

User keyword: "#AI"
    ↓
Kept as: #AI

User keyword: "electric cars"
    ↓
Converted to: #electriccars
```

#### Actor Input Configuration

```json
{
  "hashtags": ["artificialintelligence", "machinelearning", "AI"],
  "resultsLimit": 50,
  "resultsType": "posts"
}
```

#### Actor Output Fields

| Field                | Type    | Description                                           |
| -------------------- | ------- | ----------------------------------------------------- |
| `id`                 | string  | Instagram post ID                                     |
| `shortCode`          | string  | Instagram short code (used in URL)                    |
| `url`                | string  | Full post URL (`https://www.instagram.com/p/ABC123/`) |
| `caption`            | string  | Post caption/text                                     |
| `commentsCount`      | integer | Number of comments                                    |
| `likesCount`         | integer | Number of likes                                       |
| `videoViewCount`     | integer | Video view count (for videos/reels)                   |
| `type`               | string  | `"Image"`, `"Video"`, `"Sidecar"` (carousel)          |
| `timestamp`          | integer | Unix timestamp of post creation                       |
| `displayUrl`         | string  | Image/thumbnail URL                                   |
| `videoUrl`           | string  | Video URL (if video)                                  |
| `hashtags`           | array   | List of hashtags in caption                           |
| `mentions`           | array   | List of @mentions in caption                          |
| `ownerUsername`      | string  | Author's username                                     |
| `ownerFullName`      | string  | Author's display name                                 |
| `ownerId`            | string  | Author's Instagram user ID                            |
| `ownerProfilePicUrl` | string  | Author's avatar URL                                   |
| `ownerFollowerCount` | integer | Author's follower count (when available)              |
| `isSponsored`        | boolean | Whether the post is sponsored/ad                      |
| `locationName`       | string  | Tagged location name                                  |
| `locationId`         | string  | Tagged location ID                                    |
| `alt`                | string  | Alt text for the image                                |
| `childPosts`         | array   | Carousel slide data (for Sidecar type)                |

#### Python Implementation

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")

run_input = {
    "hashtags": ["electricvehicles", "tesla"],
    "resultsLimit": 50,
    "resultsType": "posts",
}

# Run the actor
run = client.actor("apify/instagram-hashtag-scraper").call(run_input=run_input)

# Get results
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    from datetime import datetime
    timestamp = item.get("timestamp", 0)
    post_date = datetime.fromtimestamp(timestamp)

    print(f"Post: {item.get('caption', '')[:100]}")
    print(f"Author: @{item.get('ownerUsername', '')}")
    print(f"Likes: {item.get('likesCount', 0)}, Comments: {item.get('commentsCount', 0)}")
    print(f"Date: {post_date}")
    print(f"URL: {item.get('url', '')}")
    print("---")
```

---

### 3.3 Alternative: Official Instagram Graph API

| Detail                 | Info                                                                                           |
| ---------------------- | ---------------------------------------------------------------------------------------------- |
| **Developer Portal**   | https://developers.facebook.com/                                                               |
| **IG Graph API Docs**  | https://developers.facebook.com/docs/instagram-platform/instagram-graph-api                    |
| **Hashtag Search**     | https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/hashtag-search     |
| **Business Discovery** | https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/business-discovery |

#### What You CAN Do

| Capability                               | Access           | Limitation                                      |
| ---------------------------------------- | ---------------- | ----------------------------------------------- |
| Search by hashtag (top/recent media)     | ✅ Available     | Max 30 unique hashtags per 7-day rolling window |
| View post details (likes, comments)      | ✅ Available     | Only for the hashtag search results             |
| Business Discovery (competitor profiles) | ✅ Available     | Public profile data only                        |
| Your own account insights                | ✅ Available     | Impressions, reach, followers                   |
| Other users' private data                | ❌ Not available | Never accessible                                |

#### What You CANNOT Do

- ❌ Search across ALL Instagram posts by keyword (only hashtag search, limited to 30 unique tags/week)
- ❌ Get data from personal accounts (only Business/Creator accounts connected to Facebook Page)
- ❌ Access direct messages
- ❌ Get follower lists of other accounts
- ❌ Full text search (only hashtag-based)

#### Setup Requirements

1. Facebook Developer Account → https://developers.facebook.com/
2. Create a Facebook App
3. Link an Instagram Business/Creator account
4. Connect to a Facebook Page
5. Request `instagram_basic`, `instagram_manage_insights` permissions
6. Submit for App Review (takes 2-6 weeks)

#### Verdict for MVP

❌ **Not recommended for MVP** — setup is complex, takes weeks for approval, and only works for accounts you own. Use Apify instead.

---

### 3.4 Alternative: Instaloader (Python Library)

| Detail            | Info                                       |
| ----------------- | ------------------------------------------ |
| **Repository**    | https://github.com/instaloader/instaloader |
| **Documentation** | https://instaloader.github.io/             |
| **Install**       | `pip install instaloader`                  |
| **Cost**          | Free (open-source)                         |

#### How It Works

```python
import instaloader

L = instaloader.Instaloader()

# ⚠️ Requires Instagram account login
L.login("your_username", "your_password")

# Search by hashtag
hashtag = instaloader.Hashtag.from_name(L.context, "artificialintelligence")

for post in hashtag.get_top_posts():
    print(f"Caption: {post.caption[:100]}")
    print(f"Likes: {post.likes}, Comments: {post.comments}")
    print(f"Date: {post.date}")
```

#### ⚠️ Risks

| Risk               | Severity  | Description                                               |
| ------------------ | --------- | --------------------------------------------------------- |
| Account ban        | 🔴 High   | Instagram detects scraping and bans the logged-in account |
| IP block           | 🔴 High   | Your server IP gets blocked                               |
| CAPTCHA challenges | 🟡 Medium | Frequent CAPTCHA prompts                                  |
| Rate limiting      | 🟡 Medium | Instagram limits requests aggressively                    |
| ToS violation      | 🟡 Medium | Violates Instagram Terms of Service                       |

#### Verdict for MVP

⚠️ **Not recommended** — requires a burner Instagram account, high ban risk, and unreliable in production.

---

### 3.5 Alternative: RapidAPI Instagram APIs

| API Name                       | Link                                  | Free Tier | Paid       |
| ------------------------------ | ------------------------------------- | --------- | ---------- |
| Instagram Scraper API          | https://rapidapi.com/search/instagram | Varies    | $10–$50/mo |
| Instagram Data API             | Search RapidAPI marketplace           | Varies    | Varies     |
| Instagram Bulk Profile Scraper | Search RapidAPI marketplace           | Varies    | Varies     |

> Check individual API ratings and recent reviews. Quality varies significantly.

---

### 3.6 Instagram Data Points Available

| Category       | Data Point                       | Via Apify            | Via Official API          |
| -------------- | -------------------------------- | -------------------- | ------------------------- |
| **Content**    | Caption text                     | ✅                   | ✅                        |
|                | Media URL (image)                | ✅                   | ✅                        |
|                | Video URL                        | ✅                   | ✅                        |
|                | Post URL                         | ✅                   | ✅                        |
|                | Post type (Image/Video/Carousel) | ✅                   | ✅                        |
|                | Alt text                         | ✅                   | ✅                        |
|                | Carousel slides                  | ✅                   | ✅                        |
|                | Hashtags list                    | ✅                   | ✅ (from caption parsing) |
|                | @Mentions list                   | ✅                   | ✅ (from caption parsing) |
| **Engagement** | Like count                       | ✅                   | ✅                        |
|                | Comment count                    | ✅                   | ✅                        |
|                | Video view count                 | ✅                   | ✅                        |
|                | Save count                       | ❌                   | ✅ (own content only)     |
|                | Share count                      | ❌                   | ❌ (never available)      |
| **Author**     | Username                         | ✅                   | ✅                        |
|                | Display name                     | ✅                   | ✅ (Business Discovery)   |
|                | Follower count                   | ✅ (sometimes)       | ✅ (Business Discovery)   |
|                | Profile image URL                | ✅                   | ✅                        |
|                | Is verified                      | ✅ (sometimes)       | ✅                        |
|                | Bio                              | ❌ (hashtag scraper) | ✅ (Business Discovery)   |
| **Metadata**   | Post ID                          | ✅                   | ✅                        |
|                | Short code                       | ✅                   | ✅                        |
|                | Timestamp                        | ✅                   | ✅                        |
|                | Location name                    | ✅                   | ✅                        |
|                | Location ID                      | ✅                   | ✅                        |
|                | Is sponsored/ad                  | ✅                   | ❌                        |

---

### 3.7 Instagram Implementation Plan

```
Step 1: Convert user keywords to hashtag format
        "artificial intelligence" → "artificialintelligence"
Step 2: Call Apify Instagram Hashtag Scraper actor
Step 3: Receive JSON results from Apify dataset
Step 4: Normalize to unified schema
Step 5: Filter by user's timeframe (timestamp → datetime comparison)
Step 6: Deduplicate by post ID
Step 7: Store in database
```

---

### 3.8 Instagram Rate Limits & Quotas

#### Apify Limits (same as Twitter — shared account)

| Resource                  | Free Tier                         |
| ------------------------- | --------------------------------- |
| Monthly credits           | $5 combined (shared with Twitter) |
| Typical cost per 50 posts | ~$0.05–$0.20                      |
| Estimated posts/month     | ~1,000–5,000                      |
| Concurrent runs           | 1                                 |
| Memory per run            | 128 MB                            |

#### Tips for Efficient Usage

- Batch all keywords into a single actor run (saves credits)
- Set reasonable `resultsLimit` (50–100 per keyword)
- Use scheduled runs instead of on-demand for repeated collection
- Cache results locally to avoid re-collecting

---

## 4. Platform 3: Web Browsing

### 4.1 Understanding "Web Browsing" Data

When the client says "web browsing," they mean: **search the entire internet for any webpage, news article, blog post, or forum discussion that matches the user's keywords within their timeframe**.

This requires two steps:

```
STEP 1: DISCOVERY          →  Find URLs matching keywords (search engines)
STEP 2: EXTRACTION          →  Get the full text from those URLs (content extraction)
```

No single API does both. We combine search APIs (to find URLs) with extraction libraries (to get full content).

---

### 4.2 All Available Options — Search Engines

| #   | Option                                  | How It Works                    | Monthly Cost                  | API Key                    | Rate Limit                     | Timeframe Filter        | Quality         |
| --- | --------------------------------------- | ------------------------------- | ----------------------------- | -------------------------- | ------------------------------ | ----------------------- | --------------- |
| 1   | **DuckDuckGo (duckduckgo-search)**      | Python lib queries DDG directly | ✅ $0                         | ❌ None needed             | ~20-30 req/min (be respectful) | ✅ `timelimit` param    | ⭐⭐⭐⭐ Good   |
| 2   | **Google Custom Search API**            | Official Google search API      | $0 (100/day free) then $5/1K  | ✅ Google API key + CSE ID | 100 queries/day free           | ✅ `dateRestrict` param | ⭐⭐⭐⭐⭐ Best |
| 3   | **Bing Web Search API**                 | Microsoft Cognitive Services    | $0 (1,000/mo free) then $3/1K | ✅ Azure key               | 3 req/sec, 1K/mo free          | ✅ `freshness` param    | ⭐⭐⭐⭐ Good   |
| 4   | **SerpAPI**                             | Scrapes Google/Bing/DDG results | $50/mo (5,000 searches)       | ✅ SerpAPI key             | Plan-based                     | ✅ `tbs` date params    | ⭐⭐⭐⭐⭐ Best |
| 5   | **Brave Search API**                    | Brave's own search index        | $0 (2,000/mo free) then $3/1K | ✅ Brave API key           | 1 req/sec, 2K/mo free          | ✅ `freshness` param    | ⭐⭐⭐⭐ Good   |
| 6   | **Serper.dev**                          | Google SERP scraper API         | $0 (2,500 free) then $50/mo   | ✅ Serper API key          | Plan-based                     | ✅ `tbs` date params    | ⭐⭐⭐⭐ Good   |
| 7   | **You.com API**                         | AI-powered search               | $0 (limited)                  | ✅ You.com key             | Plan-based                     | ✅ `recency` param      | ⭐⭐⭐          |
| 8   | **Programmable Search Engine (Google)** | Google site-specific search     | $0 (100/day)                  | ✅ Same as Google CSE      | Same as Google CSE             | ✅ Same                 | ⭐⭐⭐⭐        |

#### Detailed Comparison: DuckDuckGo vs Google CSE

| Feature               | DuckDuckGo (`duckduckgo-search`)            | Google Custom Search API                       |
| --------------------- | ------------------------------------------- | ---------------------------------------------- |
| **Cost**              | ✅ 100% free                                | 100 free/day, $5/1K after                      |
| **API key**           | ✅ Not needed                               | Required (free to create)                      |
| **Setup time**        | 1 minute (`pip install`)                    | 15 minutes (create API key + CSE)              |
| **Results quality**   | Good (uses Bing index)                      | Best (Google index)                            |
| **Result count**      | Up to ~50-100 per search                    | Up to 100 per search (10 pages × 10)           |
| **Date filtering**    | ✅ `d`, `w`, `m`, `y` (day/week/month/year) | ✅ `d[N]`, `w[N]`, `m[N]` (exact day count)    |
| **News search**       | ✅ Separate `ddgs.news()` method            | ❌ Mixed with web results                      |
| **Snippet text**      | ~200 chars                                  | ~200 chars                                     |
| **Full article text** | ❌ (need Trafilatura)                       | ❌ (need Trafilatura)                          |
| **Pagination**        | Limited                                     | ✅ `start` param                               |
| **Docs**              | https://github.com/deedy5/duckduckgo_search | https://developers.google.com/custom-search/v1 |

---

### 4.3 All Available Options — News APIs

| #   | Option                   | Coverage                    | Monthly Cost                | API Key      | Date Filter                 | Articles/Request |
| --- | ------------------------ | --------------------------- | --------------------------- | ------------ | --------------------------- | ---------------- |
| 1   | **NewsAPI.org**          | 150,000+ sources worldwide  | $0 (100 req/day) to $449/mo | ✅ Free key  | ✅ `from`/`to` dates        | Up to 100        |
| 2   | **GNews API**            | Google News sources         | $0 (100 req/day) to $84/mo  | ✅ Free key  | ✅ `from`/`to` dates        | Up to 100        |
| 3   | **Bing News Search API** | Bing News index             | $0 (1,000/mo) to $3/1K      | ✅ Azure key | ✅ `freshness` param        | Up to 100        |
| 4   | **Google News RSS**      | Google News                 | ✅ $0                       | ❌ None      | ❌ Limited                  | ~20-30 per feed  |
| 5   | **Mediastack**           | 7,500+ sources              | $0 (500 req/mo) to $50/mo   | ✅ Free key  | ✅ `date` param             | Up to 100        |
| 6   | **Currents API**         | News aggregator             | ✅ $0 (600 req/day)         | ✅ Free key  | ✅ `start_date`/`end_date`  | Up to 200        |
| 7   | **The News API**         | 100K+ sources               | $0 (100 req/day) to $100/mo | ✅ Free key  | ✅ `published_after/before` | Up to 100        |
| 8   | **Event Registry**       | 300K+ sources, 40 languages | $0 (limited) to $100/mo     | ✅ Free key  | ✅ `dateStart`/`dateEnd`    | Up to 100        |

#### NewsAPI.org Detailed Info

| Detail                  | Info                         |
| ----------------------- | ---------------------------- |
| **Website**             | https://newsapi.org/         |
| **Documentation**       | https://newsapi.org/docs     |
| **Signup (free key)**   | https://newsapi.org/register |
| **Pricing**             | https://newsapi.org/pricing  |
| **Supported languages** | 14 languages                 |
| **Sources list**        | https://newsapi.org/sources  |

| Plan       | Cost    | Requests/Day | Historical | Features                                   |
| ---------- | ------- | ------------ | ---------- | ------------------------------------------ |
| Developer  | $0      | 100          | 30 days    | 100 results/request, delayed, CORS blocked |
| Business   | $449/mo | 1,000        | Unlimited  | Full content, no delay, CORS OK            |
| Enterprise | Custom  | Custom       | Unlimited  | SLA, custom feeds                          |

**Key Endpoints:**

| Endpoint                | Description                    | Key Params                                          |
| ----------------------- | ------------------------------ | --------------------------------------------------- |
| `GET /v2/everything`    | Search all articles by keyword | `q`, `from`, `to`, `language`, `sortBy`, `pageSize` |
| `GET /v2/top-headlines` | Current top headlines          | `country`, `category`, `q`                          |
| `GET /v2/sources`       | List available sources         | `language`, `country`, `category`                   |

---

### 4.4 All Available Options — Content Extraction

After finding URLs from search engines, we need to extract the full article text:

| #   | Option                       | Language | Cost              | What It Does                                       | Quality            | Install                               |
| --- | ---------------------------- | -------- | ----------------- | -------------------------------------------------- | ------------------ | ------------------------------------- |
| 1   | **Trafilatura**              | Python   | ✅ $0             | Downloads URL → extracts main text, strips ads/nav | ⭐⭐⭐⭐⭐ Best    | `pip install trafilatura`             |
| 2   | **BeautifulSoup + Requests** | Python   | ✅ $0             | Parse HTML manually                                | ⭐⭐⭐ Manual work | `pip install beautifulsoup4 requests` |
| 3   | **newspaper3k**              | Python   | ✅ $0             | Article extraction (older library)                 | ⭐⭐⭐ Good        | `pip install newspaper3k`             |
| 4   | **Goose3**                   | Python   | ✅ $0             | Article extraction                                 | ⭐⭐⭐ Good        | `pip install goose3`                  |
| 5   | **readability-lxml**         | Python   | ✅ $0             | Mozilla Readability port                           | ⭐⭐⭐⭐ Good      | `pip install readability-lxml`        |
| 6   | **Jina Reader API**          | HTTP     | $0 (rate limited) | Pass any URL → get markdown content                | ⭐⭐⭐⭐ Good      | HTTP call to `r.jina.ai/{url}`        |
| 7   | **Apify Web Scraper**        | Cloud    | $0–$49/mo         | Configurable cloud-based scraper                   | ⭐⭐⭐⭐ Good      | Apify console                         |
| 8   | **Diffbot Article API**      | HTTP     | $299/mo           | AI-powered extraction                              | ⭐⭐⭐⭐⭐ Best    | API call                              |

#### Trafilatura Deep Dive (Recommended)

| Detail            | Info                                 |
| ----------------- | ------------------------------------ |
| **Repository**    | https://github.com/adbar/trafilatura |
| **Documentation** | https://trafilatura.readthedocs.io/  |
| **Install**       | `pip install trafilatura`            |
| **License**       | Apache 2.0 (free for commercial use) |
| **Performance**   | ~0.5–2 seconds per URL               |

**What Trafilatura extracts:**

| Data                  | Extracted | How                                            |
| --------------------- | --------- | ---------------------------------------------- |
| **Main article text** | ✅        | Removes ads, nav, sidebars, footers, scripts   |
| **Title**             | ✅        | From `<title>` or `<h1>`                       |
| **Author**            | ✅        | From meta tags or byline patterns              |
| **Date**              | ✅        | From meta tags, URL patterns, content analysis |
| **Description**       | ✅        | From meta description                          |
| **Language**          | ✅        | From HTML lang attribute                       |
| **URL**               | ✅        | Canonical URL                                  |
| **Categories/tags**   | ✅        | From meta tags                                 |
| **Comments**          | Optional  | Can include or exclude                         |
| **Tables**            | Optional  | Can include or exclude                         |

**Usage:**

```python
import trafilatura

# Step 1: Download the web page
downloaded = trafilatura.fetch_url("https://example.com/article-about-AI")

# Step 2: Extract clean text
text = trafilatura.extract(
    downloaded,
    include_comments=False,   # Don't include user comments
    include_tables=True,      # Include data tables
    no_fallback=False,        # Try fallback methods if main extraction fails
    favor_precision=True,     # Prefer precision over recall
    output_format="txt",      # Plain text output
)

# Step 3: Extract with metadata
import json
result_json = trafilatura.extract(
    downloaded,
    output_format="json",
    with_metadata=True,
)
metadata = json.loads(result_json)
# metadata = {
#     "title": "Article Title",
#     "author": "John Doe",
#     "date": "2026-03-05",
#     "text": "Full article text...",
#     "description": "Meta description...",
#     "hostname": "example.com",
#     "language": "en",
# }
```

---

### 4.5 Recommended Stack

```
┌─────────────────────────────────────────────────────────────────┐
│                    WEB BROWSING COLLECTION                       │
│                                                                  │
│  LAYER 1: SEARCH (Find URLs matching keywords + timeframe)      │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │                                                          │   │
│  │  DuckDuckGo Search (PRIMARY)                             │   │
│  │  ├─ ddgs.text()  → web page results                     │   │
│  │  └─ ddgs.news()  → news article results                 │   │
│  │  Cost: $0 | No API key | No signup                       │   │
│  │  Install: pip install duckduckgo-search                  │   │
│  │  Docs: https://github.com/deedy5/duckduckgo_search      │   │
│  │                                                          │   │
│  │  Google Custom Search (SUPPLEMENTARY — optional)         │   │
│  │  ├─ Better quality results (Google index)                │   │
│  │  └─ 100 free queries/day                                │   │
│  │  Cost: $0-5/mo | Requires API key (free)                │   │
│  │  Setup: https://programmablesearchengine.google.com/     │   │
│  │                                                          │   │
│  │  NewsAPI.org (SUPPLEMENTARY — optional)                  │   │
│  │  ├─ 150K+ dedicated news sources                        │   │
│  │  └─ 100 free requests/day, exact date range filtering   │   │
│  │  Cost: $0 | Requires API key (free)                     │   │
│  │  Signup: https://newsapi.org/register                   │   │
│  │                                                          │   │
│  └──────────────────────────────────────────────────────────┘   │
│                         │                                        │
│               List of discovered URLs                            │
│                         │                                        │
│  LAYER 2: EXTRACT (Get full text from each URL)                 │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │                                                          │   │
│  │  Trafilatura                                             │   │
│  │  ├─ Downloads each URL                                  │   │
│  │  ├─ Strips ads, navigation, sidebars, footers           │   │
│  │  ├─ Extracts main article text                          │   │
│  │  ├─ Also extracts: title, author, date, language        │   │
│  │  └─ Returns clean, structured content                   │   │
│  │  Cost: $0 | No API key | Open source                    │   │
│  │  Install: pip install trafilatura                       │   │
│  │  Docs: https://trafilatura.readthedocs.io/              │   │
│  │                                                          │   │
│  └──────────────────────────────────────────────────────────┘   │
│                         │                                        │
│                 Full article content                              │
│                         │                                        │
│  LAYER 3: NORMALIZE & STORE                                     │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Map to unified schema → Deduplicate by URL             │   │
│  │  → Store in database                                    │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

---

### 4.6 Web Data Points Available

| Category       | Data Point                    | Source                           | Always Available |
| -------------- | ----------------------------- | -------------------------------- | ---------------- |
| **Content**    | Full article text (cleaned)   | Trafilatura                      | ✅ Yes           |
|                | Article title                 | Trafilatura / Search snippet     | ✅ Yes           |
|                | Article description/summary   | Trafilatura / Search snippet     | ✅ Usually       |
|                | Search snippet (200 chars)    | DuckDuckGo / Google / NewsAPI    | ✅ Yes           |
|                | Article URL                   | All search engines               | ✅ Yes           |
|                | Image URL (thumbnail)         | NewsAPI / Google                 | Sometimes        |
| **Source**     | Domain name                   | URL parsing                      | ✅ Yes           |
|                | Source/publisher name         | NewsAPI / Trafilatura            | ✅ Usually       |
|                | Source type (news/blog/forum) | Inferred from domain             | Sometimes        |
| **Author**     | Author name                   | Trafilatura / NewsAPI            | Sometimes        |
| **Dates**      | Published date                | Trafilatura / NewsAPI / DDG News | ✅ Usually       |
|                | Collected date                | Our system                       | ✅ Always        |
| **Metadata**   | Language                      | Trafilatura / HTML lang attr     | ✅ Usually       |
|                | Country                       | NewsAPI source / domain          | Sometimes        |
|                | Category/tags                 | Trafilatura meta tags            | Sometimes        |
| **Engagement** | Like count                    | ❌ Not available                 | N/A              |
|                | Comment count                 | ❌ Not available                 | N/A              |
|                | Share count                   | ❌ Not available                 | N/A              |

> Note: Unlike social media, web articles don't expose engagement metrics publicly. We store 0 for likes/comments/shares.

---

### 4.7 Web Implementation Plan

```
Step 1: User provides keywords + timeframe
Step 2: DuckDuckGo web search for each keyword (with time filter)
Step 3: DuckDuckGo news search for each keyword (with time filter)
Step 4: (Optional) Google CSE search for each keyword (with dateRestrict)
Step 5: (Optional) NewsAPI search for each keyword (with from/to dates)
Step 6: Deduplicate discovered URLs
Step 7: Filter out social media URLs (twitter.com, instagram.com, etc.)
Step 8: For each unique URL → Trafilatura: download + extract full text
Step 9: Normalize to unified schema
Step 10: Store in database
```

#### Detailed Flow

```
Keywords: ["electric vehicles", "Tesla"]
Timeframe: 2026-03-01 → 2026-03-06
        │
        ▼
┌───────────────────────────────────────────────────────┐
│  DuckDuckGo Web Search                                │
│                                                        │
│  ddgs.text("electric vehicles", timelimit="w")        │
│  → 15 URLs from blogs, articles, forums               │
│                                                        │
│  ddgs.text("Tesla", timelimit="w")                    │
│  → 15 URLs                                            │
│                                                        │
│  ddgs.news("electric vehicles", timelimit="w")        │
│  → 10 news article URLs with dates                    │
│                                                        │
│  ddgs.news("Tesla", timelimit="w")                    │
│  → 10 news article URLs                               │
│                                                        │
│  TOTAL: ~50 URLs                                       │
└──────────────────────┬────────────────────────────────┘
                       │
                       ▼
┌───────────────────────────────────────────────────────┐
│  (Optional) Google Custom Search                      │
│                                                        │
│  GET /customsearch/v1?q=electric+vehicles&dateRestrict=d6
│  → 10 more URLs (higher quality, Google-ranked)       │
│                                                        │
│  TOTAL: ~60 URLs                                       │
└──────────────────────┬────────────────────────────────┘
                       │
                       ▼
┌───────────────────────────────────────────────────────┐
│  (Optional) NewsAPI.org                               │
│                                                        │
│  GET /v2/everything?q=electric+vehicles               │
│       &from=2026-03-01&to=2026-03-06                  │
│  → 20 news articles with full metadata                │
│                                                        │
│  TOTAL: ~80 URLs                                       │
└──────────────────────┬────────────────────────────────┘
                       │
                       ▼
┌───────────────────────────────────────────────────────┐
│  DEDUPLICATION                                        │
│                                                        │
│  Remove duplicate URLs (normalize, lowercase, trim)   │
│  Remove social media URLs (twitter, instagram, etc.)  │
│  Remove non-content URLs (login pages, images, etc.)  │
│                                                        │
│  RESULT: ~45 unique content URLs                      │
└──────────────────────┬────────────────────────────────┘
                       │
                       ▼
┌───────────────────────────────────────────────────────┐
│  TRAFILATURA EXTRACTION (in batches of 5)             │
│                                                        │
│  For each URL:                                        │
│    1. Download HTML page (timeout: 15 sec)            │
│    2. Extract main article text                       │
│    3. Extract title, author, date, language           │
│    4. If text < 50 chars → skip (not meaningful)      │
│    5. Cap text at 10,000 chars                        │
│                                                        │
│  Delay 1 second between batches                       │
│                                                        │
│  RESULT: ~35 extracted articles                       │
│  (some URLs fail to download or have no content)      │
└──────────────────────┬────────────────────────────────┘
                       │
                       ▼
┌───────────────────────────────────────────────────────┐
│  NORMALIZE TO UNIFIED SCHEMA                          │
│                                                        │
│  {                                                    │
│    "platform": "web",                                 │
│    "platform_post_id": "https://example.com/article1",│
│    "text": "Full extracted article text...",           │
│    "title": "Article Title Here",                     │
│    "author_username": "example.com",                  │
│    "author_display_name": "John Doe",                 │
│    "likes": 0,                                        │
│    "comments": 0,                                     │
│    "shares": 0,                                       │
│    "post_url": "https://example.com/article1",        │
│    "published_at": "2026-03-04T10:30:00",            │
│    "matched_keyword": "electric vehicles"             │
│  }                                                    │
└──────────────────────┬────────────────────────────────┘
                       │
                       ▼
              ┌──────────────┐
              │   DATABASE   │
              └──────────────┘
```

---

### 4.8 Web Rate Limits & Quotas

| Service          | Free Tier Limit                                   | What Happens When Exceeded                    |
| ---------------- | ------------------------------------------------- | --------------------------------------------- |
| **DuckDuckGo**   | No official limit (be respectful: ~20-30 req/min) | Temporary block (wait 15 min)                 |
| **Google CSE**   | 100 queries/day                                   | Returns HTTP 429 (wait until next day or pay) |
| **NewsAPI**      | 100 requests/day                                  | Returns HTTP 429 (wait until next day)        |
| **Trafilatura**  | No limit (it's a local library)                   | Limited by download speed only                |
| **Brave Search** | 2,000 queries/month                               | Returns HTTP 429                              |

#### Best Practices

```python
# Rate limit strategy:
# 1. DuckDuckGo: Add 2-second delay between searches
# 2. Google: Track daily usage, stop at 90 queries
# 3. NewsAPI: Track daily usage, stop at 90 requests
# 4. Trafilatura: Process URLs in batches of 5, 1-sec delay between batches

import asyncio

DDGS_DELAY = 2        # seconds between DuckDuckGo searches
BATCH_SIZE = 5         # URLs to extract simultaneously
BATCH_DELAY = 1        # seconds between extraction batches
GOOGLE_DAILY_MAX = 90  # Leave 10 as buffer
NEWSAPI_DAILY_MAX = 90
```

---

## 5. Unified Data Schema

All data from Twitter, Instagram, and Web gets normalized into one consistent format:

```python
# Every collected item in the database has these columns:

class CollectedData:
    # Identity
    id: str                    # UUID (auto-generated)
    project_id: str            # Links to user's project

    # Source
    platform: str              # "twitter" | "instagram" | "web"
    platform_post_id: str      # Tweet ID / IG post ID / URL

    # Content
    text: str                  # Tweet text / IG caption / article text
    url: str                   # Direct link to original content
    media_urls: list           # Image/video URLs
    post_type: str             # "tweet" / "post" / "reel" / "article"

    # Author
    author_username: str       # @handle / IG username / domain name
    author_display_name: str   # Display name / article author
    author_profile_url: str    # Profile link
    author_followers: int      # Follower count (0 for web)
    author_verified: bool      # Verified status

    # Engagement
    likes: int                 # Like/favorite count
    comments_count: int        # Reply/comment count
    shares: int                # Retweet/share count
    views: int                 # View/impression count

    # Metadata
    hashtags: list             # Extracted hashtags
    mentions: list             # Extracted @mentions
    language: str              # Language code
    matched_keyword: str       # Which keyword triggered this result

    # Timestamps
    published_at: datetime     # When the content was published
    collected_at: datetime     # When we collected it
```

### Field Mapping by Platform

| Unified Field         | Twitter (Apify)               | Instagram (Apify)                           | Web (DDG + Trafilatura)    |
| --------------------- | ----------------------------- | ------------------------------------------- | -------------------------- |
| `platform`            | `"twitter"`                   | `"instagram"`                               | `"web"`                    |
| `platform_post_id`    | `item["id"]`                  | `item["id"]` or `item["shortCode"]`         | URL                        |
| `text`                | `item["text"]`                | `item["caption"]`                           | Trafilatura extracted text |
| `url`                 | `item["url"]`                 | `item["url"]`                               | Article URL                |
| `author_username`     | `item["author"]["userName"]`  | `item["ownerUsername"]`                     | Domain name                |
| `author_display_name` | `item["author"]["name"]`      | `item["ownerFullName"]`                     | Author from meta/article   |
| `author_followers`    | `item["author"]["followers"]` | `item["ownerFollowerCount"]`                | `0`                        |
| `likes`               | `item["likeCount"]`           | `item["likesCount"]`                        | `0`                        |
| `comments_count`      | `item["replyCount"]`          | `item["commentsCount"]`                     | `0`                        |
| `shares`              | `item["retweetCount"]`        | `0`                                         | `0`                        |
| `views`               | `item["viewCount"]`           | `item["videoViewCount"]`                    | `0`                        |
| `hashtags`            | `item["hashtags"]`            | `item["hashtags"]`                          | `[]`                       |
| `published_at`        | `item["createdAt"]`           | `datetime.fromtimestamp(item["timestamp"])` | Trafilatura date           |

---

## 6. Data Collection Pipeline

### Complete End-to-End Flow

```
┌──────────────────────────────────────────────────────────────┐
│                    USER ACTION                                │
│                                                               │
│  POST /api/projects                                          │
│  {                                                           │
│    "name": "EV Brand Monitor",                               │
│    "description": "Track electric vehicle mentions",         │
│    "keywords": ["electric vehicles", "Tesla", "EV charging"],│
│    "start_date": "2026-03-01T00:00:00Z",                    │
│    "end_date": "2026-03-06T23:59:59Z",                      │
│    "platforms": ["twitter", "instagram", "web"]              │
│  }                                                           │
└──────────────────────────┬───────────────────────────────────┘
                           │
                           │ FastAPI creates project in DB
                           │ Returns project ID to user
                           │ Triggers BackgroundTask
                           ▼
┌──────────────────────────────────────────────────────────────┐
│             DATA COLLECTION ORCHESTRATOR                      │
│             (runs in background)                              │
│                                                               │
│  1. Load project from DB (keywords, timeframe, platforms)    │
│  2. Update project status → "collecting"                     │
│  3. For each platform:                                       │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐    │
│  │  TWITTER COLLECTOR                                    │    │
│  │                                                       │    │
│  │  Apify Actor: apify/twitter-scraper                  │    │
│  │  Input: searchTerms = keywords                        │    │
│  │  Output: JSON array of tweets                         │    │
│  │  Process: Normalize → Filter dates → Deduplicate      │    │
│  │  Store: INSERT INTO collected_data                    │    │
│  └──────────────────────────────────────────────────────┘    │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐    │
│  │  INSTAGRAM COLLECTOR                                  │    │
│  │                                                       │    │
│  │  Apify Actor: apify/instagram-hashtag-scraper        │    │
│  │  Input: hashtags = keywords (converted to hashtag fmt)│    │
│  │  Output: JSON array of posts                          │    │
│  │  Process: Normalize → Filter dates → Deduplicate      │    │
│  │  Store: INSERT INTO collected_data                    │    │
│  └──────────────────────────────────────────────────────┘    │
│                                                               │
│  ┌──────────────────────────────────────────────────────┐    │
│  │  WEB BROWSING COLLECTOR                               │    │
│  │                                                       │    │
│  │  Step 1: DuckDuckGo text + news search               │    │
│  │  Step 2: (Optional) Google CSE search                 │    │
│  │  Step 3: (Optional) NewsAPI search                    │    │
│  │  Step 4: Deduplicate URLs                            │    │
│  │  Step 5: Trafilatura → extract full text              │    │
│  │  Step 6: Normalize → Store                           │    │
│  └──────────────────────────────────────────────────────┘    │
│                                                               │
│  4. Update project status → "completed"                      │
│  5. Log final summary                                        │
└──────────────────────────────────────────────────────────────┘
```

---

## 7. API Keys Setup Guide

### Step-by-Step for Each Service

#### 1. Apify Token (Required — covers Twitter + Instagram)

```
Time: 2 minutes
Cost: $0

Steps:
1. Go to https://apify.com/sign-up
2. Create free account (email/Google/GitHub)
3. Go to https://console.apify.com/account/integrations
4. Copy your "Personal API Token"
5. Add to .env: APIFY_API_TOKEN=apify_api_xxxxxxxxxxxxx
```

#### 2. Google Custom Search (Optional — better web results)

```
Time: 10 minutes
Cost: $0 (100 queries/day free)

Steps:
1. Go to https://console.cloud.google.com/
2. Create a project (or select existing)
3. Go to APIs & Services → Library
4. Search "Custom Search API" → Enable it
5. Go to APIs & Services → Credentials
6. Create Credentials → API Key → copy it
7. Go to https://programmablesearchengine.google.com/
8. Click "Add" → Name it "TalkWatch Web Search"
9. Toggle "Search the entire web" = ON
10. Click "Create" → copy the "Search Engine ID" (cx)
11. Add to .env:
    GOOGLE_API_KEY=AIzaSyxxxxxxxxxxxxxxxxxx
    GOOGLE_CSE_ID=a1b2c3d4e5xxxxxxxxx
```

#### 3. NewsAPI.org (Optional — dedicated news search)

```
Time: 1 minute
Cost: $0 (100 requests/day free)

Steps:
1. Go to https://newsapi.org/register
2. Fill in name, email, password
3. Copy your API key from the dashboard
4. Add to .env: NEWS_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxx
```

### .env Configuration Summary

```bash
# REQUIRED — covers Twitter + Instagram
APIFY_API_TOKEN=apify_api_xxxxxxxxxxxxx

# OPTIONAL — better web search results
GOOGLE_API_KEY=AIzaSyxxxxxxxxxxxxxxxxxx
GOOGLE_CSE_ID=a1b2c3d4e5xxxxxxxxx

# OPTIONAL — dedicated news article search
NEWS_API_KEY=xxxxxxxxxxxxxxxxxxxxxxxxx

# DuckDuckGo: No API key needed!
# Trafilatura: No API key needed!
```

---

## 8. Cost Analysis

### MVP Phase (Recommended)

| Service              | What It Covers               | Monthly Cost | Notes                        |
| -------------------- | ---------------------------- | ------------ | ---------------------------- |
| Apify (free tier)    | Twitter + Instagram scraping | $0           | $5 free credits/month        |
| DuckDuckGo Search    | Web search (primary)         | $0           | No API key needed            |
| Trafilatura          | Full article text extraction | $0           | Open-source library          |
| Google Custom Search | Web search (supplementary)   | $0           | 100 free queries/day         |
| NewsAPI.org          | News articles                | $0           | 100 free requests/day        |
| SQLite database      | Data storage                 | $0           | File-based, no server needed |
| **TOTAL**            |                              | **$0/month** |                              |

### Growth Phase (When client approves project)

| Service                    | Monthly Cost    | Upgrade Reason                          |
| -------------------------- | --------------- | --------------------------------------- |
| Apify Starter              | $49/mo          | More scraping capacity                  |
| Twitter Official API Basic | $100/mo         | More reliable, legal, 10K tweets/mo     |
| NewsAPI Business           | $449/mo         | Full article content, unlimited history |
| PostgreSQL (managed)       | $15-25/mo       | Production database                     |
| Server hosting             | $5-20/mo        | VPS for background collection           |
| **TOTAL**                  | **$618-643/mo** |                                         |

### Enterprise Phase

| Service                | Monthly Cost   |
| ---------------------- | -------------- |
| Apify Scale            | $499/mo        |
| Twitter Pro API        | $5,000/mo      |
| Brandwatch / Meltwater | $3,000+/mo     |
| Infrastructure         | $200-500/mo    |
| **TOTAL**              | **$8,700+/mo** |

---

## 9. Risk Assessment & Fallback Strategy

| Risk                                          | Likelihood          | Impact | Mitigation                                                           | Fallback                                                           |
| --------------------------------------------- | ------------------- | ------ | -------------------------------------------------------------------- | ------------------------------------------------------------------ |
| **Apify Twitter actor breaks** (X changes UI) | Medium              | High   | Apify maintains actors actively; they usually fix within 24-48 hours | Switch to official Twitter API ($100/mo) or SocialData.tools       |
| **Apify Instagram actor breaks**              | Medium              | High   | Same as above                                                        | Switch to official IG Graph API (limited) or RapidAPI alternatives |
| **Apify free tier credits exhausted**         | High (if heavy use) | Medium | Monitor usage, batch keywords efficiently                            | Upgrade to $49/mo Starter plan                                     |
| **DuckDuckGo blocks requests**                | Low                 | Medium | Add 2-sec delay between requests, rotate user-agent                  | Fall back to Google CSE or Brave Search API                        |
| **Google CSE daily quota hit**                | Medium              | Low    | Track usage, stop at 90/100                                          | DuckDuckGo covers the gap (no limit)                               |
| **NewsAPI daily quota hit**                   | Medium              | Low    | Track usage, prioritize important keywords                           | DuckDuckGo news search covers the gap                              |
| **Trafilatura can't extract some sites**      | Medium              | Low    | Some sites have anti-scraping; ~10-20% failure rate is normal        | Use search snippet as fallback text                                |
| **Rate limiting from target websites**        | Medium              | Low    | Batch processing with delays                                         | Skip problematic URLs, sufficient data from other URLs             |
| **Legal/ToS issues**                          | Low                 | High   | Use official APIs where possible, scrape only public data            | Switch to fully official API stack                                 |

### Fallback Priority Chain

```
TWITTER:
  Primary:   Apify Twitter Scraper ($0)
  Fallback1: SocialData.tools ($3.50/1K tweets)
  Fallback2: Official Twitter API ($100/mo)
  Fallback3: RapidAPI Twitter alternatives (varies)

INSTAGRAM:
  Primary:   Apify Instagram Hashtag Scraper ($0)
  Fallback1: Apify Instagram Scraper (full version, same cost)
  Fallback2: RapidAPI Instagram APIs (varies)
  Fallback3: Official IG Graph API (limited to owned accounts)

WEB BROWSING:
  Primary:   DuckDuckGo + Trafilatura ($0)
  Fallback1: Google CSE + Trafilatura ($0, 100/day limit)
  Fallback2: Brave Search API + Trafilatura ($0, 2K/mo limit)
  Fallback3: SerpAPI + Trafilatura ($50/mo)
```

---

## 10. Data Quality & Deduplication

### Deduplication Strategy

```python
# 1. Within a single collection run:
#    Deduplicate by platform + platform_post_id
#    key = f"{platform}:{platform_post_id}"

# 2. Against existing database records:
#    Before INSERT, check if platform_post_id already exists
#    for this project_id + platform combination

# 3. For web URLs:
#    Normalize URLs before comparison:
#    - Lowercase
#    - Strip trailing slashes
#    - Remove tracking params (utm_source, etc.)
#    - Remove fragments (#section)

import re
from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

def normalize_url(url: str) -> str:
    """Normalize URL for deduplication."""
    parsed = urlparse(url.lower().strip())

    # Remove tracking parameters
    tracking_params = {
        'utm_source', 'utm_medium', 'utm_campaign', 'utm_term',
        'utm_content', 'ref', 'fbclid', 'gclid', 'source',
    }
    query_params = parse_qs(parsed.query)
    clean_params = {
        k: v for k, v in query_params.items()
        if k not in tracking_params
    }

    clean_url = urlunparse((
        parsed.scheme,
        parsed.netloc,
        parsed.path.rstrip('/'),
        parsed.params,
        urlencode(clean_params, doseq=True),
        '',  # Remove fragment
    ))

    return clean_url
```

### Data Validation Rules

| Rule                                 | Applied To    | Action                                         |
| ------------------------------------ | ------------- | ---------------------------------------------- |
| Text must be > 10 characters         | All platforms | Skip if too short                              |
| Article text must be > 50 characters | Web only      | Skip if too short                              |
| Must have platform_post_id           | All           | Skip if missing                                |
| Date must be within timeframe        | All           | Filter out if outside range                    |
| No duplicate IDs per project         | All           | Skip if already exists                         |
| URLs must be valid HTTP(S)           | Web           | Skip if invalid                                |
| Skip social media URLs               | Web           | Filter (those are covered by other collectors) |
| Cap text at 10,000 characters        | Web           | Truncate (save DB space)                       |
| Cap text at 1,000 characters         | Twitter       | Truncate (tweets are short anyway)             |

---

## 11. Scaling Plan

### Current MVP Architecture

```
Single FastAPI Server (uvicorn)
     │
     ├── Handles API requests
     ├── Runs background tasks (sequential)
     └── SQLite database (file)
```

### Scaling Steps (When Needed)

| Step       | When                                   | What to Upgrade                        |
| ---------- | -------------------------------------- | -------------------------------------- |
| **Step 1** | >100 concurrent users                  | SQLite → PostgreSQL                    |
| **Step 2** | >50 projects collecting simultaneously | Background tasks → Celery + Redis      |
| **Step 3** | >10K collected items                   | Add Elasticsearch for search/filtering |
| **Step 4** | >100K collected items                  | Add read replicas, connection pooling  |
| **Step 5** | Real-time monitoring needed            | Add WebSocket notifications            |
| **Step 6** | Enterprise scale                       | Add Kafka, microservices, Kubernetes   |

---

## 12. Legal & Compliance

### Platform Terms of Service

| Platform             | ToS URL                                    | Key Restrictions                                            |
| -------------------- | ------------------------------------------ | ----------------------------------------------------------- |
| X (Twitter)          | https://developer.x.com/en/developer-terms | No reselling raw data, must delete suspended accounts' data |
| Instagram (Meta)     | https://developers.facebook.com/terms/     | No automated data collection without approval               |
| General web scraping | N/A                                        | Respect robots.txt, rate limits                             |

### Legal Precedents

| Case                      | Year | Ruling                                                   | Relevance                         |
| ------------------------- | ---- | -------------------------------------------------------- | --------------------------------- |
| **hiQ Labs v. LinkedIn**  | 2022 | Scraping publicly available data is not a CFAA violation | Public data scraping may be legal |
| **Meta v. BrandTotal**    | 2022 | Platforms can restrict data collection via ToS           | ToS enforcement upheld            |
| **X Corp v. Bright Data** | 2024 | Public data scraping may be allowed even against ToS     | Still evolving                    |

### Our Compliance Strategy

1. **Use managed services** (Apify) rather than direct scraping — shifts compliance burden
2. **Only collect public data** — no private accounts, no DMs, no login-required content
3. **Respect rate limits** — implement delays, don't overwhelm any service
4. **Store only necessary data** — don't store raw HTML, personal images, etc.
5. **Implement data deletion** — allow users to delete collected data
6. **Add Terms of Service** — clearly state how data is collected and used

---

## 13. Implementation Timeline

| Day        | Task                                                    | Deliverable                       |
| ---------- | ------------------------------------------------------- | --------------------------------- |
| **Day 1**  | Set up project structure, database, auth (signup/login) | Working auth endpoints            |
| **Day 2**  | Build project CRUD (create/list/get/update/delete)      | Working project management        |
| **Day 3**  | Build Twitter collector (Apify)                         | Twitter data collection working   |
| **Day 4**  | Build Instagram collector (Apify)                       | Instagram data collection working |
| **Day 5**  | Build Web Browsing collector (DDG + Trafilatura)        | Web data collection working       |
| **Day 6**  | Build data orchestrator + background tasks              | Full pipeline working end-to-end  |
| **Day 7**  | Build data retrieval endpoints (pagination, filters)    | API to view collected data        |
| **Day 8**  | Testing, bug fixes, error handling                      | Stable MVP                        |
| **Day 9**  | Documentation, .env setup guide                         | Deployment-ready                  |
| **Day 10** | Deploy to server, final testing                         | **MVP Live**                      |

---

## 14. Appendix: All Links & Resources

### Official Platform Developer Portals

| Platform                 | URL                                                                                        |
| ------------------------ | ------------------------------------------------------------------------------------------ |
| Twitter/X Developer      | https://developer.x.com/                                                                   |
| Twitter API v2 Docs      | https://developer.x.com/en/docs/twitter-api                                                |
| Twitter API Pricing      | https://developer.x.com/en/portal/products                                                 |
| Meta Developer (FB/IG)   | https://developers.facebook.com/                                                           |
| Instagram Graph API      | https://developers.facebook.com/docs/instagram-platform/instagram-graph-api                |
| Instagram Hashtag Search | https://developers.facebook.com/docs/instagram-platform/instagram-graph-api/hashtag-search |

### Apify (Twitter + Instagram Scraping)

| Resource                  | URL                                               |
| ------------------------- | ------------------------------------------------- |
| Apify Homepage            | https://apify.com/                                |
| Apify Signup (Free)       | https://apify.com/sign-up                         |
| Apify Console             | https://console.apify.com/                        |
| API Token Page            | https://console.apify.com/account/integrations    |
| Apify Pricing             | https://apify.com/pricing                         |
| Apify Python SDK          | https://github.com/apify/apify-client-python      |
| Apify API Docs            | https://docs.apify.com/api/v2                     |
| Twitter Scraper Actor     | https://apify.com/apify/twitter-scraper           |
| Instagram Hashtag Scraper | https://apify.com/apify/instagram-hashtag-scraper |
| Instagram Scraper (Full)  | https://apify.com/apify/instagram-scraper         |
| Instagram Comment Scraper | https://apify.com/apify/instagram-comment-scraper |
| Instagram Profile Scraper | https://apify.com/apify/instagram-profile-scraper |

### Web Search APIs

| Service                    | URL                                                           |
| -------------------------- | ------------------------------------------------------------- |
| DuckDuckGo Search (Python) | https://github.com/deedy5/duckduckgo_search                   |
| Google Custom Search API   | https://developers.google.com/custom-search/v1                |
| Google API Console         | https://console.cloud.google.com/apis/credentials             |
| Programmable Search Engine | https://programmablesearchengine.google.com/                  |
| Bing Web Search API        | https://www.microsoft.com/en-us/bing/apis/bing-web-search-api |
| Brave Search API           | https://brave.com/search/api/                                 |
| SerpAPI                    | https://serpapi.com/                                          |
| Serper.dev                 | https://serper.dev/                                           |

### News APIs

| Service          | URL                           |
| ---------------- | ----------------------------- |
| NewsAPI.org      | https://newsapi.org/          |
| NewsAPI Docs     | https://newsapi.org/docs      |
| NewsAPI Register | https://newsapi.org/register  |
| GNews API        | https://gnews.io/             |
| Mediastack       | https://mediastack.com/       |
| Currents API     | https://currentsapi.services/ |
| The News API     | https://www.thenewsapi.com/   |
| Event Registry   | https://eventregistry.org/    |

### Content Extraction

| Tool                 | URL                                         |
| -------------------- | ------------------------------------------- |
| Trafilatura (GitHub) | https://github.com/adbar/trafilatura        |
| Trafilatura Docs     | https://trafilatura.readthedocs.io/         |
| newspaper3k          | https://github.com/codelucas/newspaper      |
| Goose3               | https://github.com/goose3/goose3            |
| readability-lxml     | https://github.com/buriy/python-readability |
| Jina Reader API      | https://r.jina.ai/                          |

### Alternative Twitter Data Providers

| Provider             | URL                                                   |
| -------------------- | ----------------------------------------------------- |
| SocialData.tools     | https://socialdata.tools/                             |
| Bright Data          | https://brightdata.com/products/datasets/social-media |
| Phantombuster        | https://phantombuster.com/                            |
| RapidAPI Marketplace | https://rapidapi.com/collection/social-media-apis     |

### Python Libraries (pip install)

| Package           | Install Command                         | Purpose              |
| ----------------- | --------------------------------------- | -------------------- |
| FastAPI           | `pip install fastapi`                   | Web framework        |
| Uvicorn           | `pip install uvicorn[standard]`         | ASGI server          |
| SQLAlchemy        | `pip install sqlalchemy[asyncio]`       | ORM                  |
| aiosqlite         | `pip install aiosqlite`                 | SQLite async driver  |
| Apify Client      | `pip install apify-client`              | Apify API client     |
| Tweepy            | `pip install tweepy`                    | Twitter Official API |
| DuckDuckGo Search | `pip install duckduckgo-search`         | Web search           |
| Trafilatura       | `pip install trafilatura`               | Article extraction   |
| httpx             | `pip install httpx`                     | Async HTTP client    |
| Passlib           | `pip install passlib[bcrypt]`           | Password hashing     |
| python-jose       | `pip install python-jose[cryptography]` | JWT tokens           |
| Pydantic Settings | `pip install pydantic-settings`         | Config from .env     |

---

> **Document maintained by:** TalkWatch Development Team  
> **Last updated:** March 6, 2026  
> **Next review:** Before production deployment
