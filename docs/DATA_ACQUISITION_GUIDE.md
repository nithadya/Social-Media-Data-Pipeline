# TalkWatch MVP — Data Acquisition Strategy Guide

> **Version:** 1.0  
> **Date:** March 6, 2026  
> **Purpose:** Comprehensive guide to all available options for acquiring social media data across Facebook, Instagram, Twitter/X, LinkedIn, and supplementary sources.

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Official Platform APIs](#2-official-platform-apis)
   - 2.1 [Twitter / X API](#21-twitter--x-api)
   - 2.2 [Meta (Facebook & Instagram) — Graph API](#22-meta-facebook--instagram--graph-api)
   - 2.3 [LinkedIn API](#23-linkedin-api)
   - 2.4 [Reddit API](#24-reddit-api)
   - 2.5 [TikTok API](#25-tiktok-api)
   - 2.6 [YouTube Data API](#26-youtube-data-api)
3. [Third-Party Data Aggregator APIs](#3-third-party-data-aggregator-apis)
   - 3.1 [Premium Tier (Enterprise)](#31-premium-tier-enterprise)
   - 3.2 [Mid-Range Tier (Best for MVP)](#32-mid-range-tier-best-for-mvp)
   - 3.3 [Data-as-a-Service / Scraping APIs](#33-data-as-a-service--scraping-apis)
4. [News & Web Monitoring APIs](#4-news--web-monitoring-apis)
5. [NLP & AI Services for Analysis](#5-nlp--ai-services-for-analysis)
   - 5.1 [Sentiment & Emotion Analysis](#51-sentiment--emotion-analysis)
   - 5.2 [Entity Recognition & Topic Modeling](#52-entity-recognition--topic-modeling)
   - 5.3 [AI Chatbot / Conversational AI](#53-ai-chatbot--conversational-ai)
6. [Graph Visualization Libraries](#6-graph-visualization-libraries)
7. [Export & Reporting Tools](#7-export--reporting-tools)
8. [Notification & Alert Delivery](#8-notification--alert-delivery)
9. [Influencer & Audience Intelligence APIs](#9-influencer--audience-intelligence-apis)
10. [Infrastructure & Storage](#10-infrastructure--storage)
11. [Comparison Matrix](#11-comparison-matrix)
12. [Recommended Architecture](#12-recommended-architecture)
13. [Phased Implementation Plan](#13-phased-implementation-plan)
14. [Legal & Compliance Considerations](#14-legal--compliance-considerations)
15. [Cost Estimation Summary](#15-cost-estimation-summary)

---

## 1. Executive Summary

TalkWatch requires data from multiple social media platforms to deliver sentiment analysis, engagement metrics, influencer discovery, trend comparisons, and more. The challenge is that **every major social platform has significantly tightened API access** since 2023.

**Recommended approach:** A hybrid strategy combining:

- **Official APIs** for client-owned properties (free or low cost, fully compliant)
- **One mid-tier aggregator API** (e.g., Brand24 or Mention) as the primary data backbone
- **Supplementary APIs** (Apify, NewsAPI) to fill gaps
- **Self-hosted NLP models** for sentiment/emotion analysis to reduce per-call costs

This gives ~85–90% coverage at approximately **$600–$1,200/month** in data costs for an MVP.

---

## 2. Official Platform APIs

### 2.1 Twitter / X API

| Detail               | Info                                                            |
| -------------------- | --------------------------------------------------------------- |
| **Portal**           | https://developer.x.com/                                        |
| **Documentation**    | https://developer.x.com/en/docs                                 |
| **Apply for Access** | https://developer.x.com/en/portal/petition/essential/basic-info |
| **Status Page**      | https://api.twitterstat.us/                                     |

#### Pricing Tiers

| Tier       | Monthly Cost | Tweet Reads  | Tweet Writes | Key Endpoints                                |
| ---------- | ------------ | ------------ | ------------ | -------------------------------------------- |
| Free       | $0           | N/A          | 1,500/mo     | Post tweets only                             |
| Basic      | $100         | 10,000/mo    | 3,000/mo     | Search (recent), user lookup, tweet lookup   |
| Pro        | $5,000       | 1,000,000/mo | 300,000/mo   | Full-archive search, filtered stream, counts |
| Enterprise | $42,000+     | Negotiable   | Negotiable   | Full firehose, compliance, PowerTrack        |

#### Available Data Points

- Tweet text, media, URLs, created_at timestamp
- Author: username, display name, follower count, verified status, profile image
- Engagement: likes, retweets, quotes, replies, impressions (Pro+), bookmark count
- Entities: hashtags, mentions, URLs, cashtags, annotations
- Context annotations (topics, entities identified by Twitter)
- Conversation threading (in_reply_to, conversation_id)
- Geo: place, coordinates (if user enabled)
- Language detection

#### Key Endpoints

| Endpoint                       | Description                    | Min Tier |
| ------------------------------ | ------------------------------ | -------- |
| `GET /2/tweets/search/recent`  | Search tweets from last 7 days | Basic    |
| `GET /2/tweets/search/all`     | Full-archive search (all time) | Pro      |
| `GET /2/tweets/counts/recent`  | Tweet volume counts (7 days)   | Basic    |
| `GET /2/tweets/counts/all`     | Tweet volume counts (all time) | Pro      |
| `POST /2/tweets/search/stream` | Real-time filtered stream      | Pro      |
| `GET /2/users/:id`             | User profile lookup            | Basic    |
| `GET /2/users/:id/followers`   | User followers list            | Basic    |
| `GET /2/users/:id/tweets`      | User timeline                  | Basic    |

#### Rate Limits (Pro Tier)

| Endpoint        | Requests/15 min        | Requests/24 hr |
| --------------- | ---------------------- | -------------- |
| Tweet search    | 300                    | N/A            |
| User lookup     | 300                    | N/A            |
| Filtered stream | 50 rules, 1 connection | N/A            |
| Tweet counts    | 300                    | N/A            |

#### Relevant Libraries

| Language | Library             | Link                                                     |
| -------- | ------------------- | -------------------------------------------------------- |
| Python   | `tweepy`            | https://github.com/tweepy/tweepy                         |
| Python   | `python-twitter-v2` | https://github.com/sns-sdks/python-twitter               |
| Node.js  | `twitter-api-v2`    | https://github.com/PLhery/node-twitter-api-v2            |
| Node.js  | `twitter-api-sdk`   | https://github.com/twitterdev/twitter-api-typescript-sdk |

#### MVP Recommendation

Start with **Basic** ($100/mo) for proof of concept. Upgrade to **Pro** ($5,000/mo) when real-time monitoring and full-archive search are needed.

---

### 2.2 Meta (Facebook & Instagram) — Graph API

| Detail                   | Info                                                                        |
| ------------------------ | --------------------------------------------------------------------------- |
| **Developer Portal**     | https://developers.facebook.com/                                            |
| **Graph API Docs**       | https://developers.facebook.com/docs/graph-api/                             |
| **Instagram Graph API**  | https://developers.facebook.com/docs/instagram-platform/instagram-graph-api |
| **Meta Content Library** | https://developers.facebook.com/docs/content-library-api/                   |
| **Rate Limit Guide**     | https://developers.facebook.com/docs/graph-api/overview/rate-limiting/      |

#### Access Levels

| API                         | Who Can Use                                              | Apply At                                                            |
| --------------------------- | -------------------------------------------------------- | ------------------------------------------------------------------- |
| Facebook Pages API          | Any Facebook App with appropriate permissions            | https://developers.facebook.com/apps/                               |
| Instagram Graph API         | Business/Creator accounts linked via Meta Business Suite | Same as above                                                       |
| Instagram Basic Display API | **DEPRECATED** (Dec 2024)                                | N/A                                                                 |
| Meta Content Library API    | Approved academic researchers & qualifying organizations | https://developers.facebook.com/docs/content-library-api/get-access |
| CrowdTangle                 | **SHUT DOWN** (June 2024)                                | N/A                                                                 |

#### Facebook — Available Data (Pages API)

> ⚠️ You can ONLY access Pages that the authenticated user manages, or publicly accessible Page posts.

| Data Point                             | Endpoint                                       | Access Level                              |
| -------------------------------------- | ---------------------------------------------- | ----------------------------------------- |
| Page posts (text, media, link)         | `GET /{page-id}/posts`                         | `pages_read_engagement` permission        |
| Post reactions (like, love, wow, etc.) | `GET /{post-id}/reactions`                     | `pages_read_engagement`                   |
| Post comments                          | `GET /{post-id}/comments`                      | `pages_read_engagement`                   |
| Post shares count                      | `GET /{post-id}?fields=shares`                 | `pages_read_engagement`                   |
| Page insights (reach, impressions)     | `GET /{page-id}/insights`                      | `pages_read_engagement` + `read_insights` |
| Page fans count                        | `GET /{page-id}?fields=fan_count`              | Standard access                           |
| Page follower demographics             | `GET /{page-id}/insights/page_fans_gender_age` | `read_insights`                           |

#### Instagram — Available Data (Graph API)

> ⚠️ Requires a **Business** or **Creator** Instagram account connected to a Facebook Page.

| Data Point                                 | Endpoint                                                    | Notes                                   |
| ------------------------------------------ | ----------------------------------------------------------- | --------------------------------------- |
| Media (posts, stories, reels)              | `GET /{ig-user-id}/media`                                   | Owner's media only                      |
| Media insights (reach, impressions, saves) | `GET /{media-id}/insights`                                  | Owner's media only                      |
| Comments on media                          | `GET /{media-id}/comments`                                  | Public comments                         |
| Hashtag search                             | `GET /ig_hashtag_search`                                    | Returns hashtag ID                      |
| Hashtag recent/top media                   | `GET /{hashtag-id}/recent_media`                            | 30 unique hashtags/7 days               |
| Business discovery (competitor profiles)   | `GET /{ig-user-id}?fields=business_discovery.username(...)` | Public profile data only                |
| Audience demographics                      | `GET /{ig-user-id}/insights`                                | followers_by_age, gender, city, country |
| Stories insights                           | `GET /{ig-user-id}/stories`                                 | 24-hour window                          |

#### Meta Content Library API

This is Meta's replacement for CrowdTangle. It provides access to **public content across Facebook and Instagram** for research purposes.

| Feature         | Detail                                                               |
| --------------- | -------------------------------------------------------------------- |
| **Access**      | Must apply and be approved                                           |
| **Eligibility** | Academic researchers, non-profits, approved organizations            |
| **Data**        | Public Facebook posts, public Instagram posts, public Groups content |
| **Search**      | Keyword search across public content                                 |
| **Limits**      | Research use only, no commercial use (check latest terms)            |
| **Apply**       | https://developers.facebook.com/docs/content-library-api/get-access  |

#### Relevant Libraries

| Language | Library                   | Link                                    |
| -------- | ------------------------- | --------------------------------------- |
| Python   | `facebook-sdk`            | https://github.com/mobolic/facebook-sdk |
| Python   | `instagrapi` (unofficial) | https://github.com/subzeroid/instagrapi |
| Node.js  | `fb`                      | https://www.npmjs.com/package/fb        |

#### MVP Recommendation

- Use **Facebook Pages API** + **Instagram Graph API** for client-owned accounts (free).
- Apply for **Meta Content Library API** for broader public data access.
- Supplement with **Brand24** or **Apify** for competitor/market monitoring.

---

### 2.3 LinkedIn API

| Detail                       | Info                                                                       |
| ---------------------------- | -------------------------------------------------------------------------- |
| **Developer Portal**         | https://developer.linkedin.com/                                            |
| **API Documentation**        | https://learn.microsoft.com/en-us/linkedin/                                |
| **Marketing API**            | https://learn.microsoft.com/en-us/linkedin/marketing/                      |
| **Community Management API** | https://learn.microsoft.com/en-us/linkedin/marketing/community-management/ |
| **Partner Program**          | https://business.linkedin.com/marketing-solutions/marketing-partners       |

#### Access Programs

| Program                              | What You Get                                          | How to Apply                                    |
| ------------------------------------ | ----------------------------------------------------- | ----------------------------------------------- |
| **Consumer API**                     | Sign In with LinkedIn, basic profile                  | Register app at https://developer.linkedin.com/ |
| **Marketing API**                    | Company page management, ad analytics, follower stats | Apply via developer portal                      |
| **Community Management API**         | Post, comment, react on org pages, mentions           | Must be approved for Marketing API first        |
| **LinkedIn Content Suggestions API** | Trending content recommendations                      | Marketing Partner only                          |
| **Advertising API**                  | Campaign management, reporting                        | Marketing Partner approval                      |

#### Available Data (with Marketing API approval)

| Data Point            | Endpoint                                      | Notes                                   |
| --------------------- | --------------------------------------------- | --------------------------------------- |
| Organization posts    | `GET /organizationPosts`                      | Company page posts                      |
| Post statistics       | `GET /organizationalEntityShareStatistics`    | Impressions, clicks, engagement, shares |
| Follower statistics   | `GET /organizationalEntityFollowerStatistics` | Count, demographics                     |
| Follower demographics | Via follower statistics                       | Seniority, industry, function, country  |
| Share statistics      | `GET /shares/{id}`                            | Individual post metrics                 |
| UGC Posts             | `GET /ugcPosts`                               | User-generated content on company page  |
| Comment text          | `GET /socialActions/{id}/comments`            | Comments on posts                       |

#### Key Limitations

- **No access to personal feeds or posts** (only organization/company pages)
- **No keyword search** across the platform
- **No competitor page data** (only pages the authenticated user admins)
- **Approval process** takes 2–6 weeks
- Rate limits: ~100 requests/day for most endpoints

#### Relevant Libraries

| Language | Library                         | Link                                                |
| -------- | ------------------------------- | --------------------------------------------------- |
| Python   | `linkedin-api` (unofficial)     | https://github.com/tomquirk/linkedin-api            |
| Python   | `python-linkedin-v2`            | https://github.com/HootsuiteLabs/python-linkedin-v2 |
| Node.js  | LinkedIn REST API (direct HTTP) | Use `axios` or `node-fetch`                         |

#### MVP Recommendation

LinkedIn is the **most restricted** platform. For MVP:

- Get **Marketing API** approval for client-owned company pages
- Use **Brand24** or **Mention** for LinkedIn mention monitoring
- Use **Apify LinkedIn scrapers** cautiously for public profile data

---

### 2.4 Reddit API

| Detail            | Info                                                                                 |
| ----------------- | ------------------------------------------------------------------------------------ |
| **API Portal**    | https://www.reddit.com/dev/api/                                                      |
| **Documentation** | https://www.reddit.com/wiki/api/                                                     |
| **Register App**  | https://www.reddit.com/prefs/apps                                                    |
| **Rate Limits**   | https://support.reddithelp.com/hc/en-us/articles/16160228947852-Reddit-Data-API-Wiki |

#### Pricing

| Tier                        | Cost           | Rate Limits                          |
| --------------------------- | -------------- | ------------------------------------ |
| Free (non-commercial)       | $0             | 100 requests/minute with OAuth       |
| Free (commercial, <100 QPS) | $0             | 100 queries/sec (check latest terms) |
| Enterprise                  | Contact Reddit | Higher limits, compliance data       |

#### Available Data

| Data Point                     | Endpoint                                     |
| ------------------------------ | -------------------------------------------- |
| Subreddit posts                | `GET /r/{subreddit}/new` or `/hot` or `/top` |
| Search posts by keyword        | `GET /search?q={keyword}`                    |
| Post comments                  | `GET /r/{subreddit}/comments/{article}`      |
| User profile                   | `GET /user/{username}/about`                 |
| Post score, upvotes, downvotes | Included in post data                        |
| Awards, flair                  | Included in post data                        |

#### Relevant Libraries

| Language | Library     | Link                                        |
| -------- | ----------- | ------------------------------------------- |
| Python   | `praw`      | https://github.com/praw-dev/praw            |
| Python   | `asyncpraw` | https://github.com/praw-dev/asyncpraw       |
| Node.js  | `snoowrap`  | https://github.com/not-an-aardvark/snoowrap |

#### Data Provider

| Provider   | Link                    | Notes                     |
| ---------- | ----------------------- | ------------------------- |
| SocialGrep | https://socialgrep.com/ | Reddit analytics & export |

---

### 2.5 TikTok API

| Detail               | Info                                                 |
| -------------------- | ---------------------------------------------------- |
| **Developer Portal** | https://developers.tiktok.com/                       |
| **Research API**     | https://developers.tiktok.com/products/research-api/ |
| **Display API**      | https://developers.tiktok.com/products/display-api/  |

#### Access Programs

| API                        | Access                        | Data                                                          |
| -------------------------- | ----------------------------- | ------------------------------------------------------------- |
| **Research API**           | Academic/approved researchers | Video search, user info, comments, followers (non-commercial) |
| **Display API**            | Approved developers           | Embed videos, user info, video list                           |
| **Content Posting API**    | Approved developers           | Post videos on behalf of users                                |
| **Commercial Content API** | Marketing partners            | Ad metrics, branded content                                   |

#### MVP Note

TikTok access is limited. For MVP, use **Brand24** or **Apify TikTok Scraper** (`apify/tiktok-scraper`) for TikTok data.

---

### 2.6 YouTube Data API

| Detail               | Info                                                                 |
| -------------------- | -------------------------------------------------------------------- |
| **API Console**      | https://console.cloud.google.com/apis/library/youtube.googleapis.com |
| **Documentation**    | https://developers.google.com/youtube/v3                             |
| **Quota Calculator** | https://developers.google.com/youtube/v3/determine_quota_cost        |

#### Pricing

| Tier     | Daily Quota      | Cost                    |
| -------- | ---------------- | ----------------------- |
| Free     | 10,000 units/day | $0                      |
| Extended | Apply via form   | $0 (must justify usage) |

#### Available Data

| Data Point                                | API Method                        | Quota Cost |
| ----------------------------------------- | --------------------------------- | ---------- |
| Search videos by keyword                  | `search.list`                     | 100 units  |
| Video details (title, description, tags)  | `videos.list`                     | 1 unit     |
| Video statistics (views, likes, comments) | `videos.list` (part=statistics)   | 1 unit     |
| Comment threads                           | `commentThreads.list`             | 1 unit     |
| Channel details                           | `channels.list`                   | 1 unit     |
| Channel subscribers count                 | `channels.list` (part=statistics) | 1 unit     |
| Playlist items                            | `playlistItems.list`              | 1 unit     |

#### Relevant Libraries

| Language | Library                    | Link                                                   |
| -------- | -------------------------- | ------------------------------------------------------ |
| Python   | `google-api-python-client` | https://github.com/googleapis/google-api-python-client |
| Node.js  | `googleapis`               | https://github.com/googleapis/google-api-nodejs-client |

---

## 3. Third-Party Data Aggregator APIs

### 3.1 Premium Tier (Enterprise)

These providers offer comprehensive, multi-platform social listening with enterprise-grade reliability.

#### Brandwatch

| Detail         | Info                                   |
| -------------- | -------------------------------------- |
| **Website**    | https://www.brandwatch.com/            |
| **API Docs**   | https://developers.brandwatch.com/docs |
| **Pricing**    | Starting ~$800/mo (custom quotes)      |
| **Free Trial** | Demo available on request              |

**Coverage:** Twitter/X, Facebook, Instagram, YouTube, Reddit, TikTok, Forums, Blogs, News, Review Sites, Podcasts (100M+ sources)

**Key Features:**

- Full historical data access (years of backdata)
- Built-in sentiment analysis (40+ languages)
- Image recognition (detects logos in images/videos)
- Demographic inference
- Influencer identification & scoring
- Topic & trend detection
- AI-powered insights
- Custom dashboards & reporting API
- Emoji analysis

**API Capabilities:**

- Query mentions by keyword, date, platform
- Retrieve aggregated metrics (volume, sentiment, demographics)
- Export individual mentions with full metadata
- Webhook support for real-time alerts

---

#### Meltwater

| Detail      | Info                                             |
| ----------- | ------------------------------------------------ |
| **Website** | https://www.meltwater.com/                       |
| **API**     | Available for enterprise customers               |
| **Pricing** | Enterprise (custom quotes, typically $4,000+/mo) |

**Coverage:** Social media (all major) + Print + Broadcast + Online News + Podcasts

**Key Features:**

- Media intelligence (social + traditional media combined)
- Social listening & analytics
- Influencer discovery
- Consumer insights
- Competitive benchmarking
- PR & communications tools
- API for data export

---

#### Sprinklr

| Detail      | Info                              |
| ----------- | --------------------------------- |
| **Website** | https://www.sprinklr.com/         |
| **Pricing** | Enterprise (typically $2,000+/mo) |

**Coverage:** 30+ social and messaging channels

**Key Features:**

- Unified Customer Experience Management (CXM)
- AI-powered social listening
- Sentiment in 100+ languages
- Competitive intelligence
- Influencer marketing
- Full API access

---

#### Talkwalker (by Hootsuite)

| Detail       | Info                           |
| ------------ | ------------------------------ |
| **Website**  | https://www.talkwalker.com/    |
| **API Docs** | https://api.talkwalker.com/doc |
| **Pricing**  | Starting ~$9,600/yr ($800/mo)  |

**Coverage:** 150M+ websites, social networks, print, broadcast, podcasts

**Key Features:**

- Blue Silk™ AI for sentiment & theme detection
- Visual analytics (image & video recognition)
- Virality prediction
- Crisis detection
- Custom AI models
- Demographics and psychographics
- Full REST API

---

### 3.2 Mid-Range Tier (Best for MVP)

#### ⭐ Brand24 (TOP RECOMMENDATION FOR MVP)

| Detail                | Info                                        |
| --------------------- | ------------------------------------------- |
| **Website**           | https://brand24.com/                        |
| **API Documentation** | https://docs.brand24.com/                   |
| **Pricing Page**      | https://brand24.com/pricing/                |
| **Free Trial**        | 14 days free: https://brand24.com/register/ |

**Pricing:**

| Plan       | Monthly Cost | Projects | Mentions | Results | Historical Data | API Access |
| ---------- | ------------ | -------- | -------- | ------- | --------------- | ---------- |
| Individual | $79/mo       | 3        | 2K/mo    | 2K      | 12 months       | ❌         |
| Team       | $149/mo      | 7        | 5K/mo    | 5K      | 12 months       | ❌         |
| Pro        | $199/mo      | 12       | 25K/mo   | 25K     | 24 months       | ✅         |
| Enterprise | $399/mo      | 25+      | 100K/mo  | 100K    | 24 months       | ✅ Full    |

**Coverage:** Twitter/X, Facebook, Instagram, LinkedIn, TikTok, YouTube, Reddit, Twitch, Telegram, Forums, Blogs, News, Podcasts, Review Sites, Web

**API Endpoints:**

| Endpoint                | Description                                              |
| ----------------------- | -------------------------------------------------------- |
| `GET /mentions`         | Retrieve mentions by keyword project, date range, source |
| `GET /mentions/{id}`    | Get single mention details                               |
| `GET /mentions/count`   | Volume counts over time                                  |
| `GET /mentions/stats`   | Aggregated statistics (sentiment, sources, influence)    |
| `GET /projects`         | List keyword monitoring projects                         |
| `GET /mentions/authors` | Top authors / influencers                                |

**Each mention includes:**

- Text content & URL
- Source platform
- Author name, username, avatar, follower count
- Sentiment (positive / negative / neutral) with score
- Influence score (1-10)
- Reach & engagement metrics
- Location (if available)
- Language
- Date/time

---

#### Mention

| Detail         | Info                             |
| -------------- | -------------------------------- |
| **Website**    | https://mention.com/             |
| **API Docs**   | https://dev.mention.com/current/ |
| **Pricing**    | https://mention.com/en/pricing/  |
| **Free Trial** | 14 days free                     |

**Pricing:**

| Plan    | Monthly Cost | Alerts    | Mentions | API Access |
| ------- | ------------ | --------- | -------- | ---------- |
| Solo    | $41/mo       | 2         | 5K/mo    | ❌         |
| Pro     | $83/mo       | 5         | 10K/mo   | ✅         |
| ProPlus | $149/mo      | 7         | 20K/mo   | ✅         |
| Company | Custom       | Unlimited | Custom   | ✅ Full    |

**Coverage:** Twitter, Facebook, Instagram, Reddit, YouTube, Forums, Blogs, News, Web

**API Capabilities:**

- Fetch alerts and mentions
- Filter by source, language, sentiment
- Retrieve mention statistics
- Webhook notifications for new mentions

---

#### Awario

| Detail      | Info                         |
| ----------- | ---------------------------- |
| **Website** | https://awario.com/          |
| **API**     | Available on Enterprise plan |
| **Pricing** | https://awario.com/pricing/  |

**Pricing:**

| Plan       | Monthly Cost | Topics | Mentions | API |
| ---------- | ------------ | ------ | -------- | --- |
| Starter    | $49/mo       | 3      | 30K/mo   | ❌  |
| Pro        | $149/mo      | 15     | 150K/mo  | ❌  |
| Enterprise | $399/mo      | 50+    | 500K/mo  | ✅  |

**Key Features:**

- Boolean search (complex queries)
- Non-social web crawling (finds mentions on any website)
- Leads feature (identifies potential customers)
- Sentiment analysis
- Influencer identification
- Share of voice comparison

---

#### Socialbakers (Emplifi)

| Detail      | Info                                        |
| ----------- | ------------------------------------------- |
| **Website** | https://emplifi.io/ (formerly Socialbakers) |
| **Pricing** | Custom (starting ~$200/mo)                  |

**Coverage:** Facebook, Instagram, Twitter, YouTube, LinkedIn, TikTok, Pinterest

**Key Features:**

- AI-powered social media analytics
- Competitive benchmarking (key strength)
- Influencer discovery & vetting
- Content intelligence
- Audience analysis (demographics)
- Persona mapping
- API for data export

---

### 3.3 Data-as-a-Service / Scraping APIs

#### ⭐ Apify

| Detail                         | Info                                         |
| ------------------------------ | -------------------------------------------- |
| **Website**                    | https://apify.com/                           |
| **Store (Pre-built scrapers)** | https://apify.com/store                      |
| **API Docs**                   | https://docs.apify.com/api/v2                |
| **Python SDK**                 | https://github.com/apify/apify-client-python |
| **Node.js SDK**                | https://github.com/apify/apify-client-js     |
| **Pricing**                    | https://apify.com/pricing                    |

**Pricing:**

| Plan       | Monthly Cost | Platform Credits | Included              |
| ---------- | ------------ | ---------------- | --------------------- |
| Free       | $0           | $5/mo credits    | 1 actor, limited runs |
| Starter    | $49/mo       | $49 credits      | Unlimited actors      |
| Scale      | $499/mo      | $499 credits     | Priority support      |
| Enterprise | Custom       | Custom           | SLA, dedicated infra  |

**Relevant Pre-Built Actors (Scrapers):**

| Actor                     | Link                                                         | What It Scrapes                                     |
| ------------------------- | ------------------------------------------------------------ | --------------------------------------------------- |
| Instagram Scraper         | https://apify.com/apify/instagram-scraper                    | Posts, profiles, hashtags, comments, stories, reels |
| Instagram Hashtag Scraper | https://apify.com/apify/instagram-hashtag-scraper            | Posts by hashtag                                    |
| Instagram Comment Scraper | https://apify.com/apify/instagram-comment-scraper            | All comments on a post                              |
| Facebook Pages Scraper    | https://apify.com/apify/facebook-pages-scraper               | Public page posts, reactions, comments              |
| Facebook Posts Scraper    | https://apify.com/apify/facebook-posts-scraper               | Posts from public pages/groups                      |
| Twitter Scraper           | https://apify.com/apify/twitter-scraper                      | Tweets, profiles, search results                    |
| LinkedIn Profile Scraper  | https://apify.com/apify/linkedin-profile-scraper             | Public LinkedIn profiles                            |
| LinkedIn Posts Scraper    | https://apify.com/curious_coder/linkedin-post-search-scraper | LinkedIn posts by search                            |
| TikTok Scraper            | https://apify.com/apify/tiktok-scraper                       | Videos, profiles, hashtags, comments                |
| YouTube Scraper           | https://apify.com/bernardo/youtube-scraper                   | Videos, channels, comments                          |
| Reddit Scraper            | https://apify.com/trudax/reddit-scraper                      | Posts, comments, subreddits                         |
| Google News Scraper       | https://apify.com/lhotanova/google-news-scraper              | News articles by keyword                            |

**Usage Pattern:**

```
1. Select actor from store → Configure keywords/URLs → Run
2. Results stored in Apify Dataset → Download via API (JSON/CSV)
3. Schedule runs (hourly/daily) via Apify Scheduler
4. Webhook on completion → triggers your data pipeline
```

---

#### Bright Data

| Detail                    | Info                                                  |
| ------------------------- | ----------------------------------------------------- |
| **Website**               | https://brightdata.com/                               |
| **Social Media Datasets** | https://brightdata.com/products/datasets/social-media |
| **Web Scraper IDE**       | https://brightdata.com/products/web-scraper           |
| **Pricing**               | https://brightdata.com/pricing                        |

**Products Relevant to TalkWatch:**

| Product              | Starting Cost     | Description                         |
| -------------------- | ----------------- | ----------------------------------- |
| Ready-made Datasets  | $500+/dataset     | Pre-collected social media datasets |
| Web Scraper IDE      | $500+/mo          | Build and run custom scrapers       |
| Scraping Browser     | $0.10/page        | Headless browser for dynamic sites  |
| SERP API             | $2.50/1K requests | Search engine results               |
| Social Media Proxies | $15/GB            | Residential proxies for scraping    |

---

#### Phantombuster

| Detail            | Info                                    |
| ----------------- | --------------------------------------- |
| **Website**       | https://phantombuster.com/              |
| **Phantom Store** | https://phantombuster.com/phantombuster |
| **API Docs**      | https://phantombuster.com/api           |
| **Pricing**       | https://phantombuster.com/pricing       |

**Pricing:**

| Plan    | Monthly Cost | Phantom Slots | Execution Time |
| ------- | ------------ | ------------- | -------------- |
| Starter | $69/mo       | 5             | 20 hrs/mo      |
| Pro     | $159/mo      | 15            | 80 hrs/mo      |
| Team    | $439/mo      | 50            | 300 hrs/mo     |

**Relevant Phantoms (Automated Scrapers):**

| Phantom                     | Platform  | What It Does                              |
| --------------------------- | --------- | ----------------------------------------- |
| LinkedIn Search Export      | LinkedIn  | Export search results (people, companies) |
| LinkedIn Profile Scraper    | LinkedIn  | Scrape public profile data                |
| Instagram Hashtag Collector | Instagram | Collect posts for hashtags                |
| Instagram Profile Scraper   | Instagram | Scrape public profile + posts             |
| Twitter Follower Collector  | Twitter   | Export followers of any account           |
| Twitter Search Export       | Twitter   | Export search results                     |
| Facebook Page Liker Export  | Facebook  | Export users who liked a page             |

---

#### RapidAPI — Social Media APIs Marketplace

| Detail                | Info                                              |
| --------------------- | ------------------------------------------------- |
| **Website**           | https://rapidapi.com/                             |
| **Social Media APIs** | https://rapidapi.com/collection/social-media-apis |

**Notable APIs on RapidAPI:**

| API Name                 | Link            | Platforms      | Pricing     |
| ------------------------ | --------------- | -------------- | ----------- |
| Social Media Data API    | Search RapidAPI | Multi-platform | Freemium    |
| Twitter API (unofficial) | Search RapidAPI | Twitter        | From $0     |
| Instagram Data API       | Search RapidAPI | Instagram      | From $0     |
| LinkedIn Data API        | Search RapidAPI | LinkedIn       | From $10/mo |
| TikTok Data API          | Search RapidAPI | TikTok         | From $0     |

> ⚠️ Third-party APIs on RapidAPI vary in reliability. Always check ratings, recent reviews, and uptime before committing.

---

## 4. News & Web Monitoring APIs

#### NewsAPI

| Detail            | Info                        |
| ----------------- | --------------------------- |
| **Website**       | https://newsapi.org/        |
| **Documentation** | https://newsapi.org/docs    |
| **Pricing**       | https://newsapi.org/pricing |

**Pricing:**

| Plan       | Cost    | Requests  | Features                                 |
| ---------- | ------- | --------- | ---------------------------------------- |
| Developer  | $0      | 100/day   | Headlines + everything, 1-month lookback |
| Business   | $449/mo | 1,000/day | Full article content, no CORS limit      |
| Enterprise | Custom  | Custom    | Unlimited historical, priority support   |

**Endpoints:**

- `GET /v2/everything` — Search 150,000+ sources by keyword, date, language, source
- `GET /v2/top-headlines` — Breaking news by country, category, source
- `GET /v2/sources` — List available news sources

---

#### GNews API

| Detail      | Info                                          |
| ----------- | --------------------------------------------- |
| **Website** | https://gnews.io/                             |
| **Pricing** | Free (100 req/day), $25.49/mo (1,000 req/day) |

---

#### Bing News Search API (Azure)

| Detail            | Info                                                                         |
| ----------------- | ---------------------------------------------------------------------------- |
| **Documentation** | https://learn.microsoft.com/en-us/bing/search-apis/bing-news-search/overview |
| **Pricing**       | 1,000 free transactions/mo, then $3/1K transactions                          |

---

#### Google Alerts (RSS)

| Detail          | Info                                                       |
| --------------- | ---------------------------------------------------------- |
| **Service**     | https://www.google.com/alerts                              |
| **Cost**        | Free                                                       |
| **Integration** | Create alert → Deliver as RSS feed → Parse with RSS reader |

#### RSS Feed Parsing Libraries

| Language | Library      | Link                                    |
| -------- | ------------ | --------------------------------------- |
| Python   | `feedparser` | https://github.com/kurtmckee/feedparser |
| Node.js  | `rss-parser` | https://github.com/rbren/rss-parser     |

---

## 5. NLP & AI Services for Analysis

### 5.1 Sentiment & Emotion Analysis

#### Self-Hosted (Free / Low Cost)

| Tool                                               | Type                       | Link                                                                    | Best For                                                       |
| -------------------------------------------------- | -------------------------- | ----------------------------------------------------------------------- | -------------------------------------------------------------- |
| **VADER**                                          | Rule-based sentiment       | https://github.com/cjhutto/vaderSentiment                               | Social media text, fast, no GPU needed                         |
| **TextBlob**                                       | Simple NLP                 | https://github.com/sloria/TextBlob                                      | Quick prototyping                                              |
| **Hugging Face Transformers**                      | ML models                  | https://huggingface.co/models?pipeline_tag=text-classification          | State-of-the-art accuracy                                      |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` | Fine-tuned sentiment model | https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest | Twitter-specific sentiment                                     |
| `j-hartmann/emotion-english-distilroberta-base`    | Emotion detection          | https://huggingface.co/j-hartmann/emotion-english-distilroberta-base    | Detects: anger, disgust, fear, joy, neutral, sadness, surprise |
| `nlptown/bert-base-multilingual-uncased-sentiment` | Multilingual sentiment     | https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment | 6 languages, 1-5 star rating                                   |
| **spaCy**                                          | NLP framework              | https://spacy.io/                                                       | Tokenization, NER, rule-based matching                         |

#### Cloud APIs (Pay-per-use)

| Service                           | Link                                                               | Pricing                                  | Features                                        |
| --------------------------------- | ------------------------------------------------------------------ | ---------------------------------------- | ----------------------------------------------- |
| **Google Cloud Natural Language** | https://cloud.google.com/natural-language                          | $1/1K docs (sentiment), $2/1K (entities) | Sentiment, entities, syntax, classification     |
| **AWS Comprehend**                | https://aws.amazon.com/comprehend/                                 | $0.0001/unit (100 chars)                 | Sentiment, entities, key phrases, language, PII |
| **Azure AI Language**             | https://azure.microsoft.com/en-us/products/ai-services/ai-language | $0.25-$1/1K text records                 | Sentiment, opinion mining, NER, key phrases     |
| **IBM Watson NLU**                | https://www.ibm.com/products/natural-language-understanding        | 1K API calls free/mo, then $0.003/call   | Sentiment, emotion, entities, concepts          |
| **MonkeyLearn**                   | https://monkeylearn.com/                                           | Free (300 queries/mo), $299/mo (10K)     | Custom text classifiers, sentiment              |

### 5.2 Entity Recognition & Topic Modeling

| Tool           | Type                     | Link                                                      | Use Case                                  |
| -------------- | ------------------------ | --------------------------------------------------------- | ----------------------------------------- |
| **spaCy NER**  | Named Entity Recognition | https://spacy.io/usage/linguistic-features#named-entities | Extract people, orgs, locations, products |
| **BERTopic**   | Topic modeling           | https://github.com/MaartenGr/BERTopic                     | Discover topics in post collections       |
| **Gensim LDA** | Topic modeling           | https://radimrehurek.com/gensim/                          | Classic topic modeling                    |
| **KeyBERT**    | Keyword extraction       | https://github.com/MaartenGr/KeyBERT                      | Extract keywords from documents           |
| **YAKE**       | Keyword extraction       | https://github.com/LIAAD/yake                             | Statistical keyword extraction            |

### 5.3 AI Chatbot / Conversational AI

For the "AI Chatbot" feature where users ask questions about their data:

| Service                         | Link                                           | Pricing                   | Best For                              |
| ------------------------------- | ---------------------------------------------- | ------------------------- | ------------------------------------- |
| **OpenAI GPT-4o / GPT-4o-mini** | https://platform.openai.com/docs/api-reference | $2.50-$10/1M input tokens | Best general reasoning, RAG-based Q&A |
| **Anthropic Claude 3.5**        | https://docs.anthropic.com/en/api              | $3-$15/1M tokens          | Long context, analytical tasks        |
| **Google Gemini**               | https://ai.google.dev/                         | $0-$3.50/1M tokens        | Multimodal, generous free tier        |
| **Mistral AI**                  | https://mistral.ai/                            | $0.25-$8/1M tokens        | Cost-effective, open source options   |
| **Ollama (self-hosted)**        | https://ollama.com/                            | Free (self-hosted)        | Local LLM, no API costs, privacy      |

**RAG (Retrieval-Augmented Generation) Frameworks:**

| Framework      | Link                                      | Use                                        |
| -------------- | ----------------------------------------- | ------------------------------------------ |
| **LangChain**  | https://github.com/langchain-ai/langchain | Build RAG pipelines, chain LLM calls       |
| **LlamaIndex** | https://github.com/run-llama/llama_index  | Index & query structured/unstructured data |
| **Haystack**   | https://github.com/deepset-ai/haystack    | End-to-end NLP pipelines                   |

**Vector Databases (for storing embeddings):**

| Database     | Link                                 | Pricing                            |
| ------------ | ------------------------------------ | ---------------------------------- |
| **Pinecone** | https://www.pinecone.io/             | Free (100K vectors), $70+/mo       |
| **Weaviate** | https://weaviate.io/                 | Open source (self-hosted) or cloud |
| **ChromaDB** | https://www.trychroma.com/           | Free, open source                  |
| **Qdrant**   | https://qdrant.tech/                 | Free (self-hosted) or $25/mo cloud |
| **pgvector** | https://github.com/pgvector/pgvector | Free (PostgreSQL extension)        |

---

## 6. Graph Visualization Libraries

For the "View Graph" feature (node graph with hashtags, users, topics):

| Library            | Language         | Link                                              | Best For                                  |
| ------------------ | ---------------- | ------------------------------------------------- | ----------------------------------------- |
| **D3.js**          | JavaScript       | https://d3js.org/                                 | Fully customizable, force-directed graphs |
| **Vis.js Network** | JavaScript       | https://visjs.github.io/vis-network/docs/network/ | Easy setup, interactive networks          |
| **Cytoscape.js**   | JavaScript       | https://js.cytoscape.org/                         | Complex networks, algorithms built in     |
| **Sigma.js**       | JavaScript       | https://www.sigmajs.org/                          | Large-scale graph rendering (WebGL)       |
| **React Flow**     | React            | https://reactflow.dev/                            | React-native flow/graph component         |
| **G6**             | JavaScript       | https://g6.antv.antgroup.com/en                   | Graph visualization by Ant Group          |
| **Gephi**          | Desktop          | https://gephi.org/                                | Offline analysis, export for web          |
| **NetworkX**       | Python (backend) | https://networkx.org/                             | Backend graph computations                |
| **Neo4j Bloom**    | Neo4j            | https://neo4j.com/product/bloom/                  | Visual exploration of Neo4j data          |

**Recommendation:** Use **Cytoscape.js** or **Vis.js Network** for the frontend (easiest to implement interactive node graphs), backed by **NetworkX** (Python) or **Neo4j** for graph computations.

---

## 7. Export & Reporting Tools

| Tool                            | Link                                | Use Case                                         |
| ------------------------------- | ----------------------------------- | ------------------------------------------------ |
| **Puppeteer** (Node.js)         | https://pptr.dev/                   | Generate PDF from HTML (charts, tables, reports) |
| **Playwright** (Node.js/Python) | https://playwright.dev/             | PDF generation, more reliable than Puppeteer     |
| **jsPDF**                       | https://github.com/parallax/jsPDF   | Client-side PDF generation                       |
| **PDFKit** (Node.js)            | https://pdfkit.org/                 | Server-side PDF creation                         |
| **WeasyPrint** (Python)         | https://weasyprint.org/             | HTML/CSS to PDF                                  |
| **Papa Parse**                  | https://www.papaparse.com/          | CSV parsing & generation (browser + Node.js)     |
| **ExcelJS**                     | https://github.com/exceljs/exceljs  | Generate Excel/XLSX files                        |
| **json2csv**                    | https://github.com/zemirco/json2csv | JSON to CSV conversion                           |
| **Chart.js**                    | https://www.chartjs.org/            | Charts for reports                               |
| **ECharts**                     | https://echarts.apache.org/         | Rich interactive charts                          |
| **Recharts**                    | https://recharts.org/               | React charting library                           |
| **ApexCharts**                  | https://apexcharts.com/             | Modern interactive charts                        |

---

## 8. Notification & Alert Delivery

| Channel             | Service                  | Link                                                                                                          | Pricing                            |
| ------------------- | ------------------------ | ------------------------------------------------------------------------------------------------------------- | ---------------------------------- |
| **Email**           | SendGrid                 | https://sendgrid.com/                                                                                         | Free (100/day), $19.95/mo (50K/mo) |
| **Email**           | Amazon SES               | https://aws.amazon.com/ses/                                                                                   | $0.10/1K emails                    |
| **Email**           | Mailgun                  | https://www.mailgun.com/                                                                                      | Free (100/day), $35/mo (50K/mo)    |
| **SMS**             | Twilio                   | https://www.twilio.com/en-us/messaging                                                                        | ~$0.0079/SMS                       |
| **SMS**             | Vonage (Nexmo)           | https://www.vonage.com/communications-apis/sms/                                                               | ~$0.0068/SMS                       |
| **Push (Web)**      | Firebase Cloud Messaging | https://firebase.google.com/docs/cloud-messaging                                                              | Free                               |
| **Push (Web)**      | OneSignal                | https://onesignal.com/                                                                                        | Free (10K subscribers)             |
| **Slack**           | Slack Webhooks           | https://api.slack.com/messaging/webhooks                                                                      | Free                               |
| **Microsoft Teams** | Teams Webhooks           | https://learn.microsoft.com/en-us/microsoftteams/platform/webhooks-and-connectors/how-to/add-incoming-webhook | Free                               |
| **In-App**          | WebSockets (Socket.io)   | https://socket.io/                                                                                            | Free (self-hosted)                 |
| **In-App**          | Pusher                   | https://pusher.com/                                                                                           | Free (200K messages/day)           |
| **Webhook**         | Custom HTTP POST         | N/A                                                                                                           | Free (self-built)                  |

#### Alert Scheduling / Job Queue

| Tool                        | Link                                     | Use Case                     |
| --------------------------- | ---------------------------------------- | ---------------------------- |
| **Bull / BullMQ** (Node.js) | https://github.com/taskforcesh/bullmq    | Redis-backed job queue       |
| **Celery** (Python)         | https://docs.celeryq.dev/                | Distributed task queue       |
| **Agenda** (Node.js)        | https://github.com/agenda/agenda         | MongoDB-backed job scheduler |
| **node-cron**               | https://github.com/node-cron/node-cron   | Simple cron-style scheduler  |
| **APScheduler** (Python)    | https://github.com/agronholm/apscheduler | Advanced Python scheduler    |

---

## 9. Influencer & Audience Intelligence APIs

Dedicated platforms for influencer discovery and audience analysis:

| Service         | Link                       | Pricing    | Features                                             |
| --------------- | -------------------------- | ---------- | ---------------------------------------------------- |
| **Modash**      | https://www.modash.io/     | $199+/mo   | 250M+ influencer database, audience analytics        |
| **HypeAuditor** | https://hypeauditor.com/   | $299+/mo   | Fraud detection, audience demographics, benchmarking |
| **Upfluence**   | https://www.upfluence.com/ | Custom     | Influencer search, campaign management               |
| **CreatorIQ**   | https://creatoriq.com/     | Enterprise | Enterprise influencer marketing                      |
| **Heepsy**      | https://www.heepsy.com/    | $69+/mo    | Influencer search, analytics                         |
| **SparkToro**   | https://sparktoro.com/     | $50+/mo    | Audience research, what they follow/read/watch       |

**Alternative (DIY) Approach:**
Calculate influencer scores internally using data from Brand24/Apify:

- Follower count weighted by engagement rate
- Content relevance (keyword match frequency)
- Network centrality (from graph analysis)
- Historical consistency

---

## 10. Infrastructure & Storage

### Databases

| Database          | Link                                 | Use In TalkWatch                                                 |
| ----------------- | ------------------------------------ | ---------------------------------------------------------------- |
| **PostgreSQL**    | https://www.postgresql.org/          | Users, projects, alert configs, structured data                  |
| **MongoDB**       | https://www.mongodb.com/             | Raw social media posts (flexible schema)                         |
| **Elasticsearch** | https://www.elastic.co/elasticsearch | Full-text search, real-time filters, aggregations                |
| **Redis**         | https://redis.io/                    | Caching, rate limiting, real-time counters                       |
| **Neo4j**         | https://neo4j.com/                   | Graph relationships (hashtag co-occurrence, influencer networks) |

### Managed Database Services

| Provider      | Service                                                                       | Link                                                   |
| ------------- | ----------------------------------------------------------------------------- | ------------------------------------------------------ |
| AWS           | RDS (PostgreSQL), DocumentDB (MongoDB-compatible), OpenSearch, ElastiCache    | https://aws.amazon.com/rds/                            |
| Azure         | Azure Database for PostgreSQL, Cosmos DB, Azure Cognitive Search, Azure Cache | https://azure.microsoft.com/en-us/products/postgresql/ |
| GCP           | Cloud SQL, Firestore, Elasticsearch (Elastic Cloud), Memorystore              | https://cloud.google.com/sql                           |
| MongoDB Atlas | Managed MongoDB                                                               | https://www.mongodb.com/atlas                          |
| Elastic Cloud | Managed Elasticsearch                                                         | https://www.elastic.co/cloud                           |
| Neo4j Aura    | Managed Neo4j                                                                 | https://neo4j.com/cloud/aura/                          |
| Supabase      | Managed PostgreSQL + Auth + Realtime                                          | https://supabase.com/                                  |

### Message Queue / Streaming

| Service           | Link                                      | Use Case                                     |
| ----------------- | ----------------------------------------- | -------------------------------------------- |
| **Apache Kafka**  | https://kafka.apache.org/                 | High-throughput real-time streaming pipeline |
| **RabbitMQ**      | https://www.rabbitmq.com/                 | Reliable message queue, simpler than Kafka   |
| **AWS SQS**       | https://aws.amazon.com/sqs/               | Managed queue, serverless                    |
| **Redis Streams** | https://redis.io/docs/data-types/streams/ | Lightweight streaming with Redis             |

### Hosting / Deployment

| Platform         | Link                          | Best For                        |
| ---------------- | ----------------------------- | ------------------------------- |
| **AWS**          | https://aws.amazon.com/       | Full-stack, enterprise scale    |
| **Azure**        | https://azure.microsoft.com/  | Microsoft ecosystem, enterprise |
| **Google Cloud** | https://cloud.google.com/     | Data & ML workloads             |
| **Vercel**       | https://vercel.com/           | Frontend (Next.js/React)        |
| **Railway**      | https://railway.app/          | Quick backend deployments       |
| **Render**       | https://render.com/           | Simple, PaaS-like experience    |
| **DigitalOcean** | https://www.digitalocean.com/ | Cost-effective VPS              |
| **Fly.io**       | https://fly.io/               | Edge deployments, containers    |

---

## 11. Comparison Matrix

### Data Aggregator APIs — Feature Comparison

| Feature              | Brand24     | Mention     | Awario         | Apify      | Brandwatch  | Meltwater   |
| -------------------- | ----------- | ----------- | -------------- | ---------- | ----------- | ----------- |
| **Twitter/X**        | ✅          | ✅          | ✅             | ✅         | ✅          | ✅          |
| **Facebook**         | ✅          | ✅          | ✅             | ✅         | ✅          | ✅          |
| **Instagram**        | ✅          | ✅          | ✅             | ✅         | ✅          | ✅          |
| **LinkedIn**         | ✅          | ❌          | ✅             | ✅         | ✅          | ✅          |
| **TikTok**           | ✅          | ❌          | ❌             | ✅         | ✅          | ✅          |
| **YouTube**          | ✅          | ✅          | ✅             | ✅         | ✅          | ✅          |
| **Reddit**           | ✅          | ✅          | ✅             | ✅         | ✅          | ✅          |
| **News/Blogs**       | ✅          | ✅          | ✅             | ✅         | ✅          | ✅          |
| **Sentiment**        | ✅ Built-in | ✅ Built-in | ✅ Built-in    | ❌ DIY     | ✅ Advanced | ✅ Advanced |
| **Influencer Score** | ✅          | ❌          | ✅             | ❌ DIY     | ✅          | ✅          |
| **API Access**       | ✅ (Pro+)   | ✅ (Pro+)   | ✅ (Ent)       | ✅ All     | ✅          | ✅          |
| **Webhooks**         | ❌          | ✅          | ❌             | ✅         | ✅          | ✅          |
| **Historical Data**  | 24 months   | 24 months   | Unlimited      | As scraped | Years       | Years       |
| **MVP Cost**         | $399/mo     | $149/mo     | $399/mo        | $49+/mo    | $800+/mo    | $4,000+/mo  |
| **Best For**         | MVP ⭐      | Budget MVP  | Boolean search | Raw data   | Enterprise  | Enterprise  |

---

## 12. Recommended Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│                        DATA SOURCES                               │
├──────────┬──────────┬──────────┬──────────┬──────────┬───────────┤
│ Twitter  │ Facebook │Instagram │ LinkedIn │ Reddit   │ News/Web  │
│  X API   │ Graph API│Graph API │ Mktg API │ PRAW     │ NewsAPI   │
│ ($100/m) │ (free)   │(free)    │ (free)   │ (free)   │ ($0-449)  │
├──────────┴──────────┴──────────┴──────────┴──────────┴───────────┤
│        Brand24 API ($399/mo) — Covers ALL of the above           │
│        + Forums, Blogs, Podcasts, Review Sites, Telegram         │
├──────────────────────────────────────────────────────────────────┤
│        Apify Actors (supplementary, $49+/mo)                     │
│        For deeper scraping when Brand24 data insufficient        │
└──────────────────────┬───────────────────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────────────────┐
│                    INGESTION LAYER                                │
│                                                                   │
│  ┌─────────────────┐    ┌──────────────────────────────────┐     │
│  │  BullMQ / Celery │    │ Scheduled Jobs (node-cron/APSch) │     │
│  │  (Job Queue)     │    │ Run collectors every 30-60 min   │     │
│  └────────┬────────┘    └──────────────┬───────────────────┘     │
│           │                            │                          │
│           ▼                            ▼                          │
│  ┌─────────────────────────────────────────────────────────┐     │
│  │  Data Normalizer                                        │     │
│  │  Platform-specific → UnifiedPost schema                 │     │
│  │  Deduplication (hash-based)                             │     │
│  └─────────────────────────────────────────────────────────┘     │
└──────────────────────┬───────────────────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────────────────┐
│                   PROCESSING LAYER                                │
│                                                                   │
│  ┌──────────────┐  ┌──────────────┐  ┌────────────────────┐     │
│  │  Sentiment    │  │  Emotion     │  │  Entity/Keyword    │     │
│  │  (VADER +     │  │  (distil-    │  │  Extraction        │     │
│  │  RoBERTa)     │  │  RoBERTa)    │  │  (spaCy + KeyBERT) │     │
│  └──────────────┘  └──────────────┘  └────────────────────┘     │
│                                                                   │
│  ┌──────────────┐  ┌──────────────┐  ┌────────────────────┐     │
│  │  Topic        │  │  Influencer  │  │  Graph Building    │     │
│  │  Modeling     │  │  Scoring     │  │  (Co-occurrence    │     │
│  │  (BERTopic)   │  │  Algorithm   │  │   + NetworkX)      │     │
│  └──────────────┘  └──────────────┘  └────────────────────┘     │
└──────────────────────┬───────────────────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────────────────┐
│                    STORAGE LAYER                                  │
│                                                                   │
│  PostgreSQL ──── Users, Projects, Alerts, Settings, Auth         │
│  MongoDB ─────── Raw posts (UnifiedPost), flexible schema        │
│  Elasticsearch ─ Full-text search, filters, aggregations         │
│  Redis ───────── Cache, sessions, rate limits, real-time counts  │
│  Neo4j ───────── Hashtag/user/topic graph relationships          │
│  pgvector ────── Embeddings for AI chatbot RAG                   │
└──────────────────────┬───────────────────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────────────────┐
│                  APPLICATION LAYER                                │
│                                                                   │
│  Backend:   Node.js (NestJS) or Python (FastAPI)                 │
│  Frontend:  React.js + Next.js                                   │
│  Charts:    ECharts / Recharts / ApexCharts                      │
│  Graphs:    Cytoscape.js / Vis.js Network                        │
│  AI Chat:   OpenAI GPT-4o + LangChain + pgvector (RAG)          │
│  PDF:       Puppeteer / Playwright for report generation         │
│  CSV:       Papa Parse / json2csv                                │
│  Auth:      NextAuth.js / Clerk / Auth0                          │
│  Alerts:    SendGrid (email) + Twilio (SMS) + Socket.io (in-app)│
│  Scheduler: BullMQ + node-cron (scheduled reports, collection)   │
└──────────────────────────────────────────────────────────────────┘
```

---

## 13. Phased Implementation Plan

### Phase 1: MVP (Month 1–2) — ~$600/mo data costs

| Component           | Tool/Service                     | Cost             | Purpose                                          |
| ------------------- | -------------------------------- | ---------------- | ------------------------------------------------ |
| Primary data source | Brand24 Pro API                  | $399/mo          | Multi-platform keyword monitoring with sentiment |
| Twitter supplement  | Twitter/X Basic API              | $100/mo          | Direct tweet data for deeper analysis            |
| News monitoring     | NewsAPI (Developer)              | $0               | News article mentions                            |
| Reddit monitoring   | Reddit API (PRAW)                | $0               | Reddit discussions                               |
| Sentiment analysis  | HuggingFace models (self-hosted) | $0               | Custom emotion/sentiment pipeline                |
| Entity extraction   | spaCy (self-hosted)              | $0               | NER, keyword extraction                          |
| AI Chatbot          | OpenAI GPT-4o-mini               | ~$20–50/mo       | User Q&A on collected data                       |
| Database            | Supabase (PostgreSQL)            | $25/mo           | Users, projects, structured data                 |
| Raw data store      | MongoDB Atlas (free tier)        | $0               | Raw social media posts                           |
| **TOTAL**           |                                  | **~$550–600/mo** |                                                  |

### Phase 2: Growth (Month 3–6) — ~$1,500/mo

| Addition               | Tool/Service                          | Cost                 |
| ---------------------- | ------------------------------------- | -------------------- |
| Instagram deep data    | Apify Instagram Scraper               | ~$100/mo             |
| LinkedIn monitoring    | Apify LinkedIn Scraper                | ~$100/mo             |
| Meta official data     | Meta Graph API (client pages)         | $0                   |
| LinkedIn official data | LinkedIn Marketing API (client pages) | $0                   |
| Full-text search       | Elasticsearch (Elastic Cloud)         | ~$100/mo             |
| Graph database         | Neo4j Aura (free tier → paid)         | $0–65/mo             |
| Enhanced NLP           | GPU hosting for ML models             | ~$50–100/mo          |
| Scheduled reports      | BullMQ + SendGrid                     | ~$20/mo              |
| Notifications          | SendGrid + Socket.io                  | ~$20/mo              |
| Upgrade AI chatbot     | OpenAI GPT-4o                         | ~$50–100/mo          |
| **TOTAL**              |                                       | **~$1,000–1,500/mo** |

### Phase 3: Scale (Month 6+) — ~$5,000+/mo

| Addition                   | Tool/Service                                 | Cost             |
| -------------------------- | -------------------------------------------- | ---------------- |
| Upgrade to enterprise data | Brandwatch or Twitter Pro API                | $800–5,000/mo    |
| Meta Content Library API   | Apply for access                             | $0 (if approved) |
| TikTok data                | Apify TikTok Scraper or Research API         | ~$100/mo         |
| Influencer platform        | Modash or HypeAuditor API                    | $199–299/mo      |
| Real-time streaming        | Apache Kafka (managed)                       | ~$200/mo         |
| Custom ML models           | Fine-tuned sentiment for specific industries | GPU costs        |
| Advanced reporting         | Custom template engine                       | Dev time         |

---

## 14. Legal & Compliance Considerations

### Platform Terms of Service

| Platform     | ToS Link                                                                  | Key Restrictions                                                           |
| ------------ | ------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Twitter/X    | https://developer.x.com/en/developer-terms                                | No reselling data, must delete suspended user data, display requirements   |
| Meta (FB/IG) | https://developers.facebook.com/terms/                                    | No scraping, no data selling, must delete on request, 24-hour data refresh |
| LinkedIn     | https://legal.linkedin.com/api-terms-of-use                               | Strictest — no scraping, no storing profile data beyond 30 days            |
| Reddit       | https://www.redditinc.com/policies/developer-terms                        | Commercial use allowed with approval, rate limits                          |
| YouTube      | https://developers.google.com/youtube/terms/api-services-terms-of-service | Cannot store data >30 days without refresh, attribution required           |

### Key Compliance Areas

| Area                  | Consideration                                                                            |
| --------------------- | ---------------------------------------------------------------------------------------- |
| **GDPR** (EU users)   | Must provide data deletion on request; anonymize where possible; privacy policy required |
| **CCPA** (California) | Similar to GDPR; right to know, delete, opt-out                                          |
| **Data Retention**    | Platform-specific retention limits (see above); implement automatic purge cycles         |
| **User Consent**      | If scraping: inform users in terms; if OAuth: request only necessary permissions         |
| **Rate Limiting**     | Respect all API rate limits; implement exponential backoff                               |
| **Attribution**       | Display proper attribution (e.g., "Data from Twitter" with logo)                         |
| **Data Resale**       | Almost all platforms prohibit reselling raw data                                         |

### Web Scraping Legal Landscape

| Case                             | Ruling                                                                         | Relevance                                     |
| -------------------------------- | ------------------------------------------------------------------------------ | --------------------------------------------- |
| **hiQ Labs v. LinkedIn** (2022)  | Scraping public data is not a CFAA violation                                   | Scraping publicly available data may be legal |
| **Meta v. BrandTotal** (2022)    | Meta can restrict data collection via ToS                                      | Platform ToS enforcement upheld               |
| **X Corp v. Bright Data** (2024) | X's ToS changes don't retroactively apply; public data scraping may be allowed | Still evolving                                |

> **Recommendation:** Prioritize official APIs and licensed data aggregators. Use scraping only for publicly available data as a supplement, and consult a lawyer for your specific jurisdiction.

---

## 15. Cost Estimation Summary

### MVP Monthly Costs

| Category        | Service                           | Monthly Cost     |
| --------------- | --------------------------------- | ---------------- |
| **Data**        | Brand24 Pro                       | $399             |
| **Data**        | Twitter Basic API                 | $100             |
| **Data**        | NewsAPI Developer                 | $0               |
| **Data**        | Reddit API                        | $0               |
| **AI**          | OpenAI GPT-4o-mini                | $30              |
| **NLP**         | Self-hosted (HuggingFace + spaCy) | $0               |
| **Database**    | Supabase (Pro)                    | $25              |
| **Database**    | MongoDB Atlas (Shared)            | $0               |
| **Cache**       | Redis (Upstash free tier)         | $0               |
| **Email**       | SendGrid (Free)                   | $0               |
| **Hosting**     | Railway / Render / DigitalOcean   | $25–50           |
|                 |                                   |                  |
| **TOTAL (MVP)** |                                   | **$579–$604/mo** |

### Growth Monthly Costs

| Category                 | Additional Services | Monthly Cost Range |
| ------------------------ | ------------------- | ------------------ |
| All MVP costs            |                     | $579–604           |
| + Apify (IG/LI scraping) |                     | $100–200           |
| + Elasticsearch          | Elastic Cloud       | $95                |
| + Neo4j                  | Aura Professional   | $65                |
| + GPU (NLP models)       | RunPod / vast.ai    | $50–100            |
| + OpenAI upgrade         | GPT-4o              | $50–100            |
| + Email upgrade          | SendGrid Essentials | $20                |
|                          |                     |                    |
| **TOTAL (Growth)**       |                     | **$959–$1,184/mo** |

### Enterprise Monthly Costs

| Category               | Services                  | Monthly Cost Range   |
| ---------------------- | ------------------------- | -------------------- |
| All Growth costs       |                           | $959–1,184           |
| + Enterprise data      | Brandwatch or Twitter Pro | $800–5,000           |
| + Influencer platform  | Modash / HypeAuditor      | $199–299             |
| + Kafka                | Confluent Cloud           | $200                 |
| + Enhanced hosting     | AWS/Azure (multi-server)  | $300–500             |
|                        |                           |                      |
| **TOTAL (Enterprise)** |                           | **$2,458–$7,183/mo** |

---

## Quick Reference — Links Index

### Official Platform Developer Portals

- Twitter/X: https://developer.x.com/
- Meta (Facebook/Instagram): https://developers.facebook.com/
- LinkedIn: https://developer.linkedin.com/
- Reddit: https://www.reddit.com/dev/api/
- TikTok: https://developers.tiktok.com/
- YouTube: https://developers.google.com/youtube/v3

### Recommended Data Aggregators

- Brand24: https://brand24.com/ | API: https://docs.brand24.com/
- Mention: https://mention.com/ | API: https://dev.mention.com/current/
- Apify: https://apify.com/ | Store: https://apify.com/store
- Brandwatch: https://www.brandwatch.com/

### NLP & AI

- Hugging Face: https://huggingface.co/models
- spaCy: https://spacy.io/
- OpenAI: https://platform.openai.com/
- LangChain: https://github.com/langchain-ai/langchain

### Graph Visualization

- Cytoscape.js: https://js.cytoscape.org/
- Vis.js: https://visjs.github.io/vis-network/
- D3.js: https://d3js.org/
- Neo4j: https://neo4j.com/

### Databases

- PostgreSQL: https://www.postgresql.org/
- MongoDB: https://www.mongodb.com/
- Elasticsearch: https://www.elastic.co/
- Redis: https://redis.io/
- Neo4j: https://neo4j.com/
- Supabase: https://supabase.com/

### Notifications & Email

- SendGrid: https://sendgrid.com/
- Twilio: https://www.twilio.com/
- Socket.io: https://socket.io/

---

> **Document maintained by:** Development Team  
> **Last updated:** March 6, 2026  
> **Next review:** Before Phase 2 start — re-evaluate API pricing and availability
