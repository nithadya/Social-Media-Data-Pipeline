# TalkWatch MVP — Backend Task Plan (12 Days)

> **Total Client Timeline:** 13 days  
> **Development Days:** 12 days (1 day buffer kept for client review / unexpected issues)  
> **Team Size:** 2 Backend Engineers (Dev A, Dev B)  
> **Scope:** Backend API only — no frontend, no deployment  
> **Platforms:** Twitter/X, Instagram, Web Browsing (all websites via Google)  
> **Start Date:** March 7, 2026 (Saturday)  
> **End Date:** March 18, 2026 (Wednesday)  
> **Buffer Day:** March 19, 2026 (Thursday) — client review / hotfixes

---

## Summary Overview

| Phase   | Days     | Dates     | Focus                                             |
| ------- | -------- | --------- | ------------------------------------------------- |
| Phase 1 | Day 1–2  | Mar 7–8   | Project Setup, Auth & User Management             |
| Phase 2 | Day 3–4  | Mar 9–10  | Project CRUD, Data Models & Endpoints             |
| Phase 3 | Day 5–7  | Mar 11–13 | Data Collectors (Twitter, Instagram, Web) + R&D   |
| Phase 4 | Day 8    | Mar 14    | Data Pipeline Orchestrator + Optional Experiments |
| Phase 5 | Day 9–10 | Mar 15–16 | R&D + LLM Chatbot Implementation                  |
| Phase 6 | Day 11   | Mar 17    | Data Export, Filtering, Experiments & Polish      |
| Phase 7 | Day 12   | Mar 18    | Testing, Bug Fixes & Documentation                |
| Buffer  | Day 13   | Mar 19    | Client review, hotfixes, scope adjustments        |

---

## Team Allocation Strategy

| Engineer  | Primary Responsibility                                            | Secondary            |
| --------- | ----------------------------------------------------------------- | -------------------- |
| **Dev A** | Auth, Project CRUD, Data endpoints, Export, Pipeline orchestrator | Testing, docs        |
| **Dev B** | All 3 data collectors, R&D (APIs, scraping, LLM), Chatbot         | Optional experiments |

### Parallel Work Calendar

```
         Dev A                              Dev B
Day 1  │ Project setup, config, DB        │ Models, schemas, security utils
Day 2  │ Auth endpoints, error handling    │ R&D: Apify actors (Twitter + IG testing)
Day 3  │ Project model + CRUD endpoints   │ Twitter collector (Apify)
Day 4  │ CollectedData model + endpoints  │ Instagram collector (Apify)
Day 5  │ Stats endpoint, status tracking  │ Web collector (Google search + extraction)
Day 6  │ Pipeline orchestrator            │ R&D: Web search options (Apify web, other APIs)
Day 7  │ Background tasks, logging        │ R&D: Optional web data experiments + integration
Day 8  │ E2E pipeline testing + fixes     │ R&D: LLM providers testing + comparison
Day 9  │ Chat models, schemas, endpoints  │ LLM service, context builder, prompt design
Day 10 │ CSV/JSON export, adv. filtering  │ Chatbot implementation + testing
Day 11 │ Rate limiting, security, polish  │ R&D: Streaming, RAG experiment, sentiment
Day 12 │ Integration testing, bug fixes   │ Documentation, final testing, handover
```

---

## Web Browsing Data — Strategy & Best Method

### Client Requirement

The client requires data from **all websites** (not limited to specific domains). Users will provide keywords and a timeframe, and the system must find and collect relevant content from across the entire web. **Client specified: use Google as the search engine.**

### Best Method: Google Search → Content Extraction

The most effective approach is a **two-step pipeline**:

1. **Step 1 — Search:** Use Google to find URLs matching user keywords + timeframe
2. **Step 2 — Extract:** Download each URL and extract the main text content

This ensures coverage of **all publicly accessible websites** — news sites, blogs, forums, corporate pages, government sites, etc.

### Web Data Collection Options

| #            | Method                                                    | How It Works                                                                                                                    | Free Tier                       | Coverage                       |
| ------------ | --------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------- | ------------------------------ |
| **Option 1** | **Google Custom Search API** (Programmable Search Engine) | Official Google API. Create a search engine that searches the entire web. Supports date filtering via `dateRestrict` parameter  | 100 queries/day free            | All websites indexed by Google |
| **Option 2** | **Apify Google Search Scraper**                           | Apify actor that scrapes Google search results pages. Returns same results as Google but without API limits. Uses Apify credits | Uses Apify free credits ($5/mo) | All websites indexed by Google |
| **Option 3** | **Apify Web Scraper**                                     | Generic Apify web scraper — can scrape any website given URLs. Useful for extracting content from pages found via Google search | Uses Apify free credits         | Any URL provided               |
| **Option 4** | **SerpAPI**                                               | Third-party API that returns Google search results in structured JSON. Supports date filtering via `tbs` parameter              | 100 searches/mo free            | All websites indexed by Google |

### Recommended Approach (Best Method)

**Primary:** Google Custom Search API — for finding URLs (official, reliable, supports date filtering)  
**Fallback:** Apify Google Search Scraper — same Google results, different access method, useful if daily API limit is reached  
**Content Extraction:** Use a content extraction library to pull main text, title, author, date from each URL found

### Why This Is the Best Method

- **Google indexes the entire web** — no other search engine has comparable coverage
- **Date filtering** — Google supports filtering by time range (past day/week/month/year or custom)
- **Structured results** — each result includes title, URL, snippet
- **Apify fallback** — since we already use Apify for Twitter/Instagram, we can reuse credits for web scraping when Google API limit is reached
- **Content extraction** — after finding URLs, we extract the full article text which gives us much more data than just search snippets
- **All sites covered** — news, blogs, forums, social discussions, government, corporate — anything Google indexes

### Web Data Pipeline Flow

```
User Keywords + Timeframe
        │
        ▼
┌─────────────────────────┐
│  Step 1: Google Search  │
│  - Send keywords to     │
│    Google Custom Search  │
│  - Apply date filter    │
│  - Get URLs + snippets  │
│  - If limit reached,    │
│    fallback to Apify    │
│    Google Scraper       │
└────────┬────────────────┘
         │ URLs list
         ▼
┌─────────────────────────┐
│  Step 2: Deduplicate    │
│  - Remove duplicate URLs│
│  - Filter out social    │
│    media URLs (we       │
│    collect those        │
│    separately)          │
└────────┬────────────────┘
         │ Unique URLs
         ▼
┌─────────────────────────┐
│  Step 3: Content Extract│
│  - Download each URL    │
│  - Extract main article │
│    text, title, author, │
│    publish date         │
│  - Skip failed URLs     │
│  - 1-sec delay between  │
│    requests             │
└────────┬────────────────┘
         │ Extracted articles
         ▼
┌─────────────────────────┐
│  Step 4: Store in DB    │
│  - Save to CollectedData│
│    with platform="web"  │
│  - Include: text, url,  │
│    title, author, date, │
│    matched keyword      │
└─────────────────────────┘
```

---

## Day-by-Day Task Breakdown

---

### DAY 1 — Saturday, March 7 — Project Setup & Foundation

#### Dev A — Project Structure & Configuration

| #    | Task                          | Description                                                                           | Est. Hours | Priority     |
| ---- | ----------------------------- | ------------------------------------------------------------------------------------- | ---------- | ------------ |
| 1.A1 | Project folder structure      | Create directory structure: models, schemas, routers, services, utils                 | 0.5h       | 🔴 Critical  |
| 1.A2 | Virtual environment setup     | Create Python venv, install base dependencies                                         | 0.5h       | 🔴 Critical  |
| 1.A3 | Configuration module          | Settings class, load from `.env` file (DB URL, JWT secret, API keys for all services) | 1h         | 🔴 Critical  |
| 1.A4 | Database setup                | Async database engine, session factory, table creation function, DB dependency        | 1h         | 🔴 Critical  |
| 1.A5 | App entry point               | App instance, CORS middleware, lifespan (DB init), router includes, health check      | 0.5h       | 🔴 Critical  |
| 1.A6 | Environment variable template | Document all required + optional environment variables with descriptions              | 0.5h       | 🟡 Important |
| 1.A7 | Dependencies file             | List all Python dependencies needed for the project                                   | 0.5h       | 🟡 Important |
| 1.A8 | Git setup                     | `.gitignore`, initial commit, push to repo                                            | 0.5h       | 🟡 Important |

#### Dev B — Models, Schemas & Security

| #    | Task                  | Description                                                                                                                                               | Est. Hours | Priority    |
| ---- | --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ----------- |
| 1.B1 | User model            | User table (id, email, username, hashed_password, is_active, created_at)                                                                                  | 1h         | 🔴 Critical |
| 1.B2 | Project model         | Project table (id, user_id FK, name, description, keywords, start_date, end_date, platforms, status, timestamps)                                          | 1h         | 🔴 Critical |
| 1.B3 | CollectedData model   | Unified data table (platform, post_id, text, url, media_urls, author info, engagement metrics, hashtags, mentions, language, matched_keyword, timestamps) | 1h         | 🔴 Critical |
| 1.B4 | User schemas          | UserCreate, UserLogin, UserResponse, TokenResponse                                                                                                        | 0.5h       | 🔴 Critical |
| 1.B5 | Project schemas       | ProjectCreate, ProjectUpdate, ProjectResponse. Validate: allowed platforms = `["twitter", "instagram", "web"]`, keywords non-empty, date range valid      | 1h         | 🔴 Critical |
| 1.B6 | CollectedData schemas | DataResponse, DataListResponse, DataFilterParams (platform, keyword, date range, sort, pagination)                                                        | 0.5h       | 🔴 Critical |
| 1.B7 | Security utilities    | Password hashing, JWT token create/verify, `get_current_user` dependency                                                                                  | 1.5h       | 🔴 Critical |

**Day 1 Total: Dev A ~5.5h + Dev B ~6.5h = 12 hours**  
**Day 1 Deliverable:** Project structure ready, all models + schemas defined, database initializes, security utils working

---

### DAY 2 — Sunday, March 8 — Auth Endpoints + Apify R&D

#### Dev A — Authentication Endpoints

| #    | Task                 | Description                                                                                          | Est. Hours | Priority     |
| ---- | -------------------- | ---------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 2.A1 | Signup endpoint      | `POST /api/auth/signup` — validate input, check duplicates, hash password, create user, return token | 1.5h       | 🔴 Critical  |
| 2.A2 | Login endpoint       | `POST /api/auth/login` — verify credentials, return JWT access token                                 | 1h         | 🔴 Critical  |
| 2.A3 | Get current user     | `GET /api/auth/me` — return authenticated user profile                                               | 0.5h       | 🔴 Critical  |
| 2.A4 | Auth testing         | Test all auth flows: signup → login → access protected route → invalid/expired token                 | 1h         | 🔴 Critical  |
| 2.A5 | Error handling setup | Global exception handlers: 401, 404, 422, 500 with consistent error response format                  | 1h         | 🟡 Important |
| 2.A6 | README               | Basic setup instructions (install, configure, run)                                                   | 1h         | 🟢 Nice      |

#### Dev B — R&D: Apify Actors (Twitter + Instagram)

| #    | Task                         | Description                                                                                                                              | Est. Hours | Priority     |
| ---- | ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 2.B1 | R&D: Apify setup             | Create account, get API token, understand console UI, credit system and limits                                                           | 0.5h       | 🔴 Critical  |
| 2.B2 | R&D: Twitter Scraper actor   | Test Twitter scraper actor via console: search terms, search modes (live/top), max results. Document all output fields and edge cases    | 2h         | 🔴 Critical  |
| 2.B3 | R&D: Instagram Hashtag actor | Test Instagram hashtag scraper actor via console: hashtag inputs, result limits, result types. Document output fields, timestamp formats | 2h         | 🔴 Critical  |
| 2.B4 | R&D: Alternative IG actors   | Compare different Instagram scraper actors — output quality, fields, cost. Document pros/cons                                            | 1h         | 🟡 Important |
| 2.B5 | R&D: Apify Python SDK        | Test Apify Python client: actor calls, dataset iteration, error handling, timeout settings. Write test script                            | 1h         | 🔴 Critical  |
| 2.B6 | R&D: Credit consumption      | Run test scrapes, record actual credit usage per run, estimate monthly capacity on free tier                                             | 0.5h       | 🟡 Important |

**Day 2 Total: Dev A ~6h + Dev B ~7h = 13 hours**  
**Day 2 Deliverable:** Full auth system working, Apify actors thoroughly tested and documented

---

### DAY 3 — Monday, March 9 — Project CRUD + Twitter Collector

#### Dev A — Project CRUD Endpoints

| #    | Task               | Description                                                                                 | Est. Hours | Priority     |
| ---- | ------------------ | ------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 3.A1 | Create project     | `POST /api/projects` — validate, save to DB, return project                                 | 1h         | 🔴 Critical  |
| 3.A2 | List projects      | `GET /api/projects` — list all projects for current user (paginated)                        | 1h         | 🔴 Critical  |
| 3.A3 | Get single project | `GET /api/projects/{id}` — project details + collection status + data counts per platform   | 1h         | 🔴 Critical  |
| 3.A4 | Update project     | `PUT /api/projects/{id}` — update name, description (owner only)                            | 1h         | 🟡 Important |
| 3.A5 | Delete project     | `DELETE /api/projects/{id}` — cascade delete all collected data + chat sessions             | 1h         | 🟡 Important |
| 3.A6 | CRUD testing       | Test all endpoints: create, list, get, update, delete. Verify owner-only access, validation | 1h         | 🔴 Critical  |

#### Dev B — Twitter/X Data Collector

| #    | Task                      | Description                                                                                                                            | Est. Hours | Priority     |
| ---- | ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 3.B1 | Twitter collector service | `TwitterCollector` class using Apify — call Twitter scraper actor with project keywords                                                | 2h         | 🔴 Critical  |
| 3.B2 | Keyword → search terms    | Convert user keywords to Twitter search format: phrases in quotes, hashtags kept, combine multiple                                     | 0.5h       | 🔴 Critical  |
| 3.B3 | Data normalization        | Map Apify Twitter output fields (text, likes, retweets, replies, views, author, date, hashtags, etc.) → unified `CollectedData` schema | 1.5h       | 🔴 Critical  |
| 3.B4 | Date filtering            | Only keep tweets where date falls within user's project timeframe (start_date → end_date)                                              | 0.5h       | 🔴 Critical  |
| 3.B5 | Deduplication             | Check post ID doesn't already exist in DB for this project before inserting                                                            | 0.5h       | 🟡 Important |
| 3.B6 | Error handling & retry    | Handle: API errors, timeout, empty results, actor failures. Retry logic (3 attempts, exponential backoff)                              | 1h         | 🟡 Important |
| 3.B7 | Testing with real data    | Run with 2-3 test keywords, verify data stored correctly, all fields populated                                                         | 1h         | 🔴 Critical  |

**Day 3 Total: Dev A ~6h + Dev B ~7h = 13 hours**  
**Day 3 Deliverable:** Full project CRUD working, Twitter collector working end-to-end

---

### DAY 4 — Tuesday, March 10 — Data Endpoints + Instagram Collector

#### Dev A — Data Retrieval Endpoints

| #    | Task                   | Description                                                                                                                           | Est. Hours | Priority     |
| ---- | ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 4.A1 | Get collected data     | `GET /api/projects/{id}/data` — paginated list with filtering (platform, keyword, date range) and sorting (date, likes, comments)     | 2h         | 🔴 Critical  |
| 4.A2 | Data statistics        | `GET /api/projects/{id}/stats` — totals, per-platform counts, per-keyword counts, date distribution, top authors, engagement averages | 2h         | 🟡 Important |
| 4.A3 | Collection status      | `GET /api/projects/{id}/status` — progress per platform (pending/collecting/completed/failed, counts, errors)                         | 1h         | 🟡 Important |
| 4.A4 | Re-collect endpoint    | `POST /api/projects/{id}/recollect` — trigger data collection again (guard against concurrent runs)                                   | 0.5h       | 🟡 Important |
| 4.A5 | Data endpoints testing | Test all data endpoints using Twitter-collected data from Day 3, verify filters/pagination/sorting                                    | 1h         | 🔴 Critical  |

#### Dev B — Instagram Data Collector

| #    | Task                           | Description                                                                                                   | Est. Hours | Priority     |
| ---- | ------------------------------ | ------------------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 4.B1 | Instagram collector service    | `InstagramCollector` class using Apify — call Instagram hashtag scraper actor                                 | 2h         | 🔴 Critical  |
| 4.B2 | Keyword → hashtag conversion   | Convert keywords to Instagram hashtag format: remove spaces, special chars, handle phrases                    | 1h         | 🔴 Critical  |
| 4.B3 | Data normalization             | Map Apify IG output fields (caption, likes, comments, username, timestamp, media URL, etc.) to unified schema | 1.5h       | 🔴 Critical  |
| 4.B4 | Date filtering                 | Convert timestamps, filter by project timeframe                                                               | 0.5h       | 🔴 Critical  |
| 4.B5 | Deduplication + error handling | Check post ID doesn't exist, handle actor failures, empty results, rate limits                                | 0.5h       | 🟡 Important |
| 4.B6 | Testing with real data         | Run with 2-3 hashtags, verify data stored correctly, all fields populated                                     | 1h         | 🔴 Critical  |

**Day 4 Total: Dev A ~6.5h + Dev B ~6.5h = 13 hours**  
**Day 4 Deliverable:** Data endpoints working with filters/pagination, Instagram collector working end-to-end

---

### DAY 5 — Wednesday, March 11 — Stats + Web Collector (Google Search)

#### Dev A — Stats & Status Tracking Enhancement

| #    | Task                        | Description                                                                                                   | Est. Hours | Priority     |
| ---- | --------------------------- | ------------------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 5.A1 | Enhanced stats              | Improve `/stats`: top 10 posts by likes, top 5 authors, daily distribution (chart-ready), engagement averages | 2h         | 🟡 Important |
| 5.A2 | Collection log model        | Track per-platform collection results (platform, items found, items stored, errors, duration, timestamp)      | 1.5h       | 🟡 Important |
| 5.A3 | Status endpoint enhancement | Detailed per-platform status with counts, errors, last collection time, duration                              | 1h         | 🟡 Important |
| 5.A4 | Data count by keyword       | Show how many items matched each keyword (helps user refine keywords)                                         | 1h         | 🟡 Important |
| 5.A5 | Code review                 | Review Dev B's Twitter + Instagram collectors, check normalization accuracy, suggest improvements             | 1h         | 🟡 Important |

#### Dev B — Web Browsing Collector (Google Search + Content Extraction)

| #    | Task                            | Description                                                                                                                                                                                         | Est. Hours | Priority     |
| ---- | ------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 5.B1 | R&D: Google Custom Search API   | Set up Google Cloud project, enable Custom Search API, create Programmable Search Engine (configured to search entire web). Test: keyword queries, `dateRestrict` param, result format, daily limit | 2h         | 🔴 Critical  |
| 5.B2 | R&D: Content extraction library | Test content extraction with 10+ diverse URLs (news sites, blogs, forums). Measure extraction quality, failure rate, speed                                                                          | 1.5h       | 🔴 Critical  |
| 5.B3 | Google search class             | `GoogleSearcher` — search by keyword with date filter, return URLs + titles + snippets                                                                                                              | 1.5h       | 🔴 Critical  |
| 5.B4 | Content extraction class        | `ContentExtractor` — download URL → extract main text + metadata (title, author, date). Timeout per URL, batch processing with delays between requests                                              | 1.5h       | 🔴 Critical  |
| 5.B5 | URL deduplication & filtering   | Normalize URLs (lowercase, strip tracking params), remove duplicates, filter out social media URLs (twitter.com, instagram.com — we collect those separately)                                       | 0.5h       | 🟡 Important |

**Day 5 Total: Dev A ~6.5h + Dev B ~7h = 13.5 hours**  
**Day 5 Deliverable:** Enhanced stats, status tracking, Google search + content extraction working

---

### DAY 6 — Thursday, March 12 — Pipeline Orchestrator + Web R&D

#### Dev A — Data Pipeline Orchestrator

| #    | Task                        | Description                                                                                                                 | Est. Hours | Priority     |
| ---- | --------------------------- | --------------------------------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 6.A1 | Data collector orchestrator | Main `collect_data_for_project()` function: load project, determine platforms, call correct collectors, update status       | 2h         | 🔴 Critical  |
| 6.A2 | Background task integration | Wire orchestrator to background tasks: project create → trigger collection. Handle: already collecting, re-collect requests | 1h         | 🔴 Critical  |
| 6.A3 | Error isolation             | If one platform collector fails, others should still complete. Store partial results + error messages per platform          | 1h         | 🟡 Important |
| 6.A4 | Collection logging          | Structured logging: start/end times, items collected per platform, errors, total duration                                   | 1h         | 🟡 Important |
| 6.A5 | Pipeline integration test   | Create project with all 3 platforms + 2 keywords → verify all collectors run → check data in DB → verify status             | 1.5h       | 🔴 Critical  |

#### Dev B — R&D: Web Browsing Options & Apify Web

| #    | Task                              | Description                                                                                                                                                                                                               | Est. Hours | Priority    |
| ---- | --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ----------- |
| 6.B1 | R&D: Apify Google Search Scraper  | Test Apify's Google Search scraper actor. Compare with Google Custom Search API: result quality, fields returned, cost (credits), date filtering support. **This is the fallback when Google API daily limit is reached** | 2h         | 🔴 Critical |
| 6.B2 | R&D: Apify Web Scraper            | Test Apify generic web scraper actor — can it extract content from URLs better than our extraction library? Compare quality, speed, credit cost                                                                           | 1h         | 🟡 R&D      |
| 6.B3 | R&D: SerpAPI (Google results)     | Test SerpAPI for Google search results. Compare: result quality, date filtering, free tier limits                                                                                                                         | 0.5h       | 🟡 R&D      |
| 6.B4 | R&D: News-specific APIs           | Test one news API (like NewsAPI or GNews) as supplement — do they catch articles Google misses? Compare coverage and quality                                                                                              | 1h         | 🟡 R&D      |
| 6.B5 | Apify Google fallback integration | `ApifyGoogleSearcher` class — use Apify Google scraper actor when Custom Search API daily limit is reached. Integrate into web collector with automatic fallback                                                          | 1.5h       | 🔴 Critical |
| 6.B6 | Web collector finalization        | `WebBrowsingCollector` orchestrator: Google Custom Search → (fallback: Apify Google) → deduplicate URLs → extract content → normalize → store in DB                                                                       | 1h         | 🔴 Critical |

**Day 6 Total: Dev A ~6.5h + Dev B ~7h = 13.5 hours**  
**Day 6 Deliverable:** Pipeline orchestrator complete, Apify Google fallback integrated, web collector finalized

---

### DAY 7 — Friday, March 13 — Full Pipeline Testing + Optional Web Experiments

#### Dev A — Background Task Hardening & Pipeline Testing

| #    | Task                        | Description                                                                                                    | Est. Hours | Priority     |
| ---- | --------------------------- | -------------------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 7.A1 | Concurrent collection guard | Prevent multiple collections for same project running simultaneously (lock via status field)                   | 1h         | 🟡 Important |
| 7.A2 | Credit monitoring           | Track Apify credit usage per run, log warning if approaching free tier limit                                   | 0.5h       | 🟢 Nice      |
| 7.A3 | Web collector integration   | Integrate finalized WebBrowsingCollector into pipeline orchestrator, test end-to-end with all 3 platforms      | 1.5h       | 🔴 Critical  |
| 7.A4 | Full pipeline E2E test      | Create project (all 3 platforms, 3 keywords, 7-day range) → wait for collection → verify data → stats → status | 2h         | 🔴 Critical  |
| 7.A5 | Fix pipeline issues         | Address any issues found during E2E testing                                                                    | 1h         | 🔴 Critical  |

#### Dev B — Optional Web Data Experiments

| #    | Task                                | Description                                                                                                                                     | Est. Hours | Priority        |
| ---- | ----------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | --------------- |
| 7.B1 | R&D: Alternative content extraction | Test an alternative content extraction approach/library with same 10 URLs. Compare: speed, accuracy, metadata quality, failure rate             | 1h         | 🟢 Optional R&D |
| 7.B2 | R&D: Jina Reader API                | Test Jina's URL-to-text extraction API as potential fallback extractor. Compare quality with primary extraction                                 | 0.5h       | 🟢 Optional R&D |
| 7.B3 | R&D: Reddit content via Google      | Experiment: search Google with `site:reddit.com {keyword}` to capture Reddit discussions. Test extraction quality for Reddit posts specifically | 0.5h       | 🟢 Optional R&D |
| 7.B4 | R&D: Forum content extraction       | Test extraction quality on popular forums (StackOverflow, Quora, specialized forums). Does our extractor handle these well?                     | 0.5h       | 🟢 Optional R&D |
| 7.B5 | R&D: PDF/document links             | Some Google results lead to PDFs or documents. Test: can we detect and handle these? Worth extracting?                                          | 0.5h       | 🟢 Optional R&D |
| 7.B6 | Content quality scoring             | Implement basic content quality filter: minimum text length, language detection, relevance scoring based on keyword density                     | 1h         | 🟡 Important    |
| 7.B7 | R&D results documentation           | Write up findings from all web experiments: what worked, what didn't, recommended priority for future integration                               | 1h         | 🟡 Important    |
| 7.B8 | Web collector polish                | Add: better error messages, retry for failed URL extractions, progress logging                                                                  | 1h         | 🟡 Important    |

**Day 7 Total: Dev A ~6h + Dev B ~6h = 12 hours**  
**Day 7 Deliverable:** All 3 collectors integrated in pipeline, E2E test passing, web experiments documented

---

### DAY 8 — Saturday, March 14 — Pipeline Polish + LLM R&D

#### Dev A — Pipeline Polish & Chat Models

| #    | Task                      | Description                                                                                                                                | Est. Hours | Priority     |
| ---- | ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ | ---------- | ------------ |
| 8.A1 | Empty results handling    | Handle gracefully: no tweets found, no IG posts, no web articles. Return meaningful status messages                                        | 0.5h       | 🟡 Important |
| 8.A2 | Large dataset handling    | Test with 500+ items per platform. Verify: insert performance, pagination speed, stats accuracy                                            | 1h         | 🟡 Important |
| 8.A3 | Data quality validation   | Validation before DB insert: text length > 10 chars, valid URL format, valid date, post_id not empty                                       | 1h         | 🟡 Important |
| 8.A4 | Keyword matching accuracy | Verify matched_keyword field is correct for all platforms. Test multi-keyword projects                                                     | 0.5h       | 🟡 Important |
| 8.A5 | Chat models               | ChatSession table (id, project_id, user_id, title, created_at). ChatMessage table (id, session_id, role, content, tokens_used, created_at) | 1h         | 🔴 Critical  |
| 8.A6 | Chat schemas              | ChatRequest (message, session_id?), ChatResponse (reply, session_id, tokens_used), ChatHistoryResponse                                     | 0.5h       | 🔴 Critical  |
| 8.A7 | Chat router skeleton      | Define all chat endpoints with placeholder logic                                                                                           | 1h         | 🔴 Critical  |

#### Dev B — R&D: LLM Providers (In-Depth)

| #    | Task                        | Description                                                                                                                                                   | Est. Hours | Priority         |
| ---- | --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ---------------- |
| 8.B1 | R&D: LLM Provider 1         | Test first LLM provider (e.g., OpenAI): chat completion API, measure response quality, latency, token count. Test with sample collected data as context       | 1.5h       | 🔴 Critical R&D  |
| 8.B2 | R&D: LLM Provider 2         | Test second LLM provider (e.g., Gemini): same tests. Compare with Provider 1 side-by-side                                                                     | 1.5h       | 🔴 Critical R&D  |
| 8.B3 | R&D: LLM Provider 3         | Test third provider (e.g., Groq/Ollama): same tests. Note speed/quality tradeoffs                                                                             | 1h         | 🟡 Important R&D |
| 8.B4 | R&D: Context window testing | Test each provider with varying context sizes: small (1K tokens), medium (5K), large (10K+) of DB data. Check when quality degrades                           | 1h         | 🔴 Critical R&D  |
| 8.B5 | R&D: Prompt engineering     | Design and iterate on system prompt: test with 5+ different prompt templates, compare answer quality, check if LLM sticks to provided data or makes things up | 1.5h       | 🔴 Critical R&D  |
| 8.B6 | LLM provider decision       | Write up comparison: quality ranking, cost ranking, latency ranking. Recommend primary + fallback provider                                                    | 0.5h       | 🔴 Critical      |

**Day 8 Total: Dev A ~5.5h + Dev B ~7h = 12.5 hours**  
**Day 8 Deliverable:** Pipeline edge cases handled, chat models ready, LLM providers thoroughly tested and ranked

---

### DAY 9 — Sunday, March 15 — LLM Service + Chat Implementation (Part 1)

#### Dev A — Chat Endpoints Implementation

| #    | Task                  | Description                                                                                                               | Est. Hours | Priority     |
| ---- | --------------------- | ------------------------------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 9.A1 | Chat endpoint         | `POST /api/projects/{id}/chat` — receive message, create/resume session, call LLM service, save messages, return response | 2h         | 🔴 Critical  |
| 9.A2 | Chat history          | `GET /api/projects/{id}/chat/history` — list all chat sessions for a project (paginated)                                  | 0.5h       | 🟡 Important |
| 9.A3 | Session messages      | `GET /api/projects/{id}/chat/{session_id}` — get all messages for a session                                               | 0.5h       | 🟡 Important |
| 9.A4 | Delete session        | `DELETE /api/projects/{id}/chat/{session_id}` — delete session and all messages                                           | 0.5h       | 🟡 Important |
| 9.A5 | New session           | `POST /api/projects/{id}/chat/new` — explicitly create new session                                                        | 0.5h       | 🟢 Nice      |
| 9.A6 | Conversation context  | Send last N messages (default 10) as conversation history so chatbot remembers previous questions                         | 1h         | 🟡 Important |
| 9.A7 | Chat endpoint testing | Test: first message (new session), follow-ups, multiple sessions, invalid project, empty message                          | 1h         | 🔴 Critical  |

#### Dev B — LLM Service & Context Builder

| #    | Task                    | Description                                                                                                                          | Est. Hours | Priority     |
| ---- | ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ---------- | ------------ |
| 9.B1 | LLM service             | Unified LLM client wrapper: support multiple providers via same interface. Config: provider, model, API key, temperature, max tokens | 2h         | 🔴 Critical  |
| 9.B2 | Provider fallback chain | If primary LLM fails (rate limit, API error), automatically try fallback provider. Log which provider was used                       | 1h         | 🟡 Important |
| 9.B3 | Context builder         | Query DB to build LLM context: fetch project stats summary + relevant collected data. Format as structured text for system prompt    | 2h         | 🔴 Critical  |
| 9.B4 | Keyword extraction      | Extract key terms from user's question → targeted DB query to include only relevant data in context (saves tokens)                   | 1h         | 🟡 Important |
| 9.B5 | System prompt template  | Finalize system prompt: role definition, data grounding instruction, "I don't know" handling, citation format, response style        | 1h         | 🔴 Critical  |

**Day 9 Total: Dev A ~6h + Dev B ~7h = 13 hours**  
**Day 9 Deliverable:** Chat endpoints working, LLM service with multi-provider support, context builder querying DB data

---

### DAY 10 — Monday, March 16 — Chatbot Finalization + Export

#### Dev A — Export & Advanced Filtering

| #     | Task               | Description                                                                                           | Est. Hours | Priority     |
| ----- | ------------------ | ----------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 10.A1 | CSV export         | `GET /api/projects/{id}/export/csv` — export collected data as downloadable CSV (respects filters)    | 1.5h       | 🟡 Important |
| 10.A2 | JSON export        | `GET /api/projects/{id}/export/json` — export as JSON file download                                   | 0.5h       | 🟡 Important |
| 10.A3 | Advanced filtering | Enhance filters: min_likes, min_comments, language, author, text search, has_media                    | 1.5h       | 🟡 Important |
| 10.A4 | Sorting options    | Sort by: date (newest/oldest), likes, comments, shares, views                                         | 0.5h       | 🟡 Important |
| 10.A5 | Enhanced stats     | Top 10 posts by likes, top 5 authors by followers, daily distribution array (chart-ready)             | 1.5h       | 🟡 Important |
| 10.A6 | Export testing     | Test CSV/JSON export with various filters, verify file format, encoding (UTF-8), large dataset export | 1h         | 🟡 Important |

#### Dev B — Chatbot Finalization & Testing

| #     | Task                    | Description                                                                                                                                            | Est. Hours | Priority     |
| ----- | ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------- | ------------ |
| 10.B1 | Token management        | Count tokens before sending to LLM. If context exceeds limit: truncate, prioritize relevant data, use summarized stats                                 | 1.5h       | 🟡 Important |
| 10.B2 | Chat with real data     | Wire chatbot to real project data: test factual questions, verify answers cite actual posts, test summary/platform-specific/keyword-specific questions | 2h         | 🔴 Critical  |
| 10.B3 | Edge case handling      | Test: empty project (no data), unrelated questions, very long questions, special characters, non-English data                                          | 1h         | 🟡 Important |
| 10.B4 | Response quality tuning | Adjust system prompt, temperature, max_tokens based on real results. Iterate until answers are consistently grounded in data                           | 1.5h       | 🔴 Critical  |
| 10.B5 | Token usage tracking    | Log token usage per message (input + output). Store in ChatMessage record for monitoring                                                               | 0.5h       | 🟢 Nice      |
| 10.B6 | Chatbot documentation   | Document: supported question types, response format, limitations, provider config                                                                      | 0.5h       | 🟡 Important |

**Day 10 Total: Dev A ~6.5h + Dev B ~7h = 13.5 hours**  
**Day 10 Deliverable:** Working chatbot answering from DB data, export endpoints, advanced filtering

---

### DAY 11 — Tuesday, March 17 — Security, Polish + Optional AI Experiments

#### Dev A — Security & API Polish

| #     | Task                       | Description                                                                                                    | Est. Hours | Priority     |
| ----- | -------------------------- | -------------------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 11.A1 | API rate limiting          | Rate limiting: 100 req/min for regular endpoints, 20 req/min for chat (LLM cost protection)                    | 1h         | 🟡 Important |
| 11.A2 | Input sanitization         | Review all endpoints: SQL injection safety (parameterized queries), XSS in text fields, validate UUIDs         | 1h         | 🟡 Important |
| 11.A3 | Config validation          | Validate required API keys on startup, warn if optional keys missing, log startup summary                      | 0.5h       | 🟢 Nice      |
| 11.A4 | CORS configuration         | Review CORS settings: restrict origins for production, allow all for dev                                       | 0.5h       | 🟡 Important |
| 11.A5 | Pagination consistency     | All list endpoints use consistent pagination (skip, limit, total_count in response)                            | 0.5h       | 🟡 Important |
| 11.A6 | Error response consistency | All errors return consistent format: `{"detail": "message", "error_code": "CODE"}`                             | 0.5h       | 🟡 Important |
| 11.A7 | Health check               | `GET /api/health` — server status, DB connection status, which services are configured                         | 0.5h       | 🟢 Nice      |
| 11.A8 | Code review chatbot        | Review LLM service, context builder, chat endpoints: error handling, token limits, prompt injection prevention | 1h         | 🟡 Important |

#### Dev B — Optional Advanced Experiments

| #     | Task                            | Description                                                                                                                               | Est. Hours | Priority        |
| ----- | ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ---------- | --------------- |
| 11.B1 | R&D: Streaming chat response    | Implement SSE (Server-Sent Events) endpoint for real-time token-by-token LLM response delivery                                            | 1.5h       | 🟢 Optional     |
| 11.B2 | R&D: Sentiment analysis         | Use LLM to classify collected posts as positive/neutral/negative. Add `sentiment` field. Test accuracy                                    | 1.5h       | 🟢 Optional R&D |
| 11.B3 | R&D: Embedding search (pre-RAG) | Embed collected data with embedding model, test cosine similarity for chat context retrieval. Compare quality vs keyword-based SQL search | 1.5h       | 🟢 Optional R&D |
| 11.B4 | R&D: LLM-generated SQL queries  | Instead of keyword extraction, let LLM generate SQL queries against our schema. Test with 5-10 questions, measure accuracy                | 1h         | 🟢 Optional R&D |
| 11.B5 | R&D: Content summarization      | Batch-summarize collected data (group by keyword/platform/day) using LLM. Pre-compute summaries to reduce real-time token usage in chat   | 1h         | 🟢 Optional R&D |
| 11.B6 | Experiments documentation       | Write up all experiment results: what worked, what's worth pursuing, recommended priority for v2                                          | 1h         | 🟡 Important    |

**Day 11 Total: Dev A ~5.5h + Dev B ~7.5h = 13 hours**  
**Day 11 Deliverable:** API secured and polished, 5 optional AI experiments completed and documented

---

### DAY 12 — Wednesday, March 18 — Testing, Bug Fixes & Documentation

#### Dev A — Integration Testing & Bug Fixes

| #     | Task                   | Description                                                                                                                               | Est. Hours | Priority     |
| ----- | ---------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 12.A1 | Full integration test  | Test complete flow: signup → login → create project → wait for collection → view data → filter → export → chat → history                  | 2h         | 🔴 Critical  |
| 12.A2 | Edge case testing      | Test: empty keywords, long keywords, special characters, 10+ keywords, overlapping dates, concurrent projects, expired JWT, invalid UUIDs | 1.5h       | 🔴 Critical  |
| 12.A3 | Error scenario testing | Test: Apify down/timeout, Google API limit reached → Apify fallback works, LLM API error, invalid API keys, DB locked                     | 1h         | 🟡 Important |
| 12.A4 | Bug fixes              | Fix all bugs discovered (buffer: 2 hours expected)                                                                                        | 2h         | 🔴 Critical  |
| 12.A5 | Handover checklist     | Verify: all 20 endpoints working, all env vars documented, dependencies complete, no hardcoded secrets, Swagger docs clean                | 0.5h       | 🔴 Critical  |

#### Dev B — Documentation & Final Testing

| #     | Task                      | Description                                                                                                                                  | Est. Hours | Priority     |
| ----- | ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ------------ |
| 12.B1 | API documentation         | Review auto-generated Swagger docs: add endpoint descriptions, request/response examples, error codes, tag grouping                          | 1.5h       | 🟡 Important |
| 12.B2 | Final README              | Setup guide: prerequisites, installation, .env configuration (required vs optional), how to run, API overview, example requests, limitations | 1.5h       | 🟡 Important |
| 12.B3 | Code cleanup              | Remove debug prints, unused imports, TODO comments. Add docstrings to all service classes. Consistent code style                             | 1h         | 🟢 Nice      |
| 12.B4 | Chatbot testing (final)   | Run 20+ diverse chat questions against real data: verify accuracy, grounding, edge cases, error handling                                     | 1h         | 🔴 Critical  |
| 12.B5 | Collector testing (final) | Re-test all 3 collectors with fresh keywords to verify they still work                                                                       | 1h         | 🟡 Important |
| 12.B6 | Bug fix support           | Help Dev A fix integration test bugs                                                                                                         | 1h         | 🔴 Critical  |

**Day 12 Total: Dev A ~7h + Dev B ~7h = 14 hours**  
**Day 12 Deliverable:** Fully tested, documented, and handover-ready backend

---

### DAY 13 — Thursday, March 19 — Buffer Day (Client Review)

| #    | Task                  | Owner | Description                                                | Est. Hours |
| ---- | --------------------- | ----- | ---------------------------------------------------------- | ---------- |
| 13.1 | Client walkthrough    | Both  | Demo the API: show all endpoints working in Swagger UI     | 1h         |
| 13.2 | Client feedback fixes | Both  | Address any immediate client feedback or scope adjustments | 2-4h       |
| 13.3 | Hotfixes              | Both  | Fix any critical bugs found during client review           | 1-2h       |
| 13.4 | Final handover        | Both  | Share repo access, .env configuration, API documentation   | 0.5h       |

**Day 13 is pure buffer — only used if needed.**

---

## R&D Time Summary

| Day       | Date   | Engineer | R&D Task                                       | Hours     | Category            |
| --------- | ------ | -------- | ---------------------------------------------- | --------- | ------------------- |
| Day 2     | Mar 8  | Dev B    | Apify account + Console setup                  | 0.5h      | Platform Setup      |
| Day 2     | Mar 8  | Dev B    | Apify Twitter Scraper actor testing            | 2h        | Data Collection     |
| Day 2     | Mar 8  | Dev B    | Apify Instagram Scraper actor testing          | 2h        | Data Collection     |
| Day 2     | Mar 8  | Dev B    | Alternative Instagram actors comparison        | 1h        | Data Collection     |
| Day 2     | Mar 8  | Dev B    | Apify Python SDK testing                       | 1h        | Data Collection     |
| Day 2     | Mar 8  | Dev B    | Apify credit consumption analysis              | 0.5h      | Cost Analysis       |
| Day 5     | Mar 11 | Dev B    | Google Custom Search API setup + testing       | 2h        | Web Search          |
| Day 5     | Mar 11 | Dev B    | Content extraction library testing (10+ URLs)  | 1.5h      | Web Extraction      |
| Day 6     | Mar 12 | Dev B    | Apify Google Search Scraper testing (fallback) | 2h        | Web Search          |
| Day 6     | Mar 12 | Dev B    | Apify Web Scraper testing                      | 1h        | Web Search          |
| Day 6     | Mar 12 | Dev B    | SerpAPI testing (Google results)               | 0.5h      | Web Search          |
| Day 6     | Mar 12 | Dev B    | News API testing (supplement)                  | 1h        | Web Search          |
| Day 7     | Mar 13 | Dev B    | Alternative content extraction testing         | 1h        | Optional Experiment |
| Day 7     | Mar 13 | Dev B    | Jina Reader API testing                        | 0.5h      | Optional Experiment |
| Day 7     | Mar 13 | Dev B    | Reddit content via Google experiment           | 0.5h      | Optional Experiment |
| Day 7     | Mar 13 | Dev B    | Forum content extraction testing               | 0.5h      | Optional Experiment |
| Day 7     | Mar 13 | Dev B    | PDF/document link handling testing             | 0.5h      | Optional Experiment |
| Day 7     | Mar 13 | Dev B    | Experiment results documentation               | 1h        | Documentation       |
| Day 8     | Mar 14 | Dev B    | LLM Provider 1 testing                         | 1.5h      | LLM                 |
| Day 8     | Mar 14 | Dev B    | LLM Provider 2 testing                         | 1.5h      | LLM                 |
| Day 8     | Mar 14 | Dev B    | LLM Provider 3 testing                         | 1h        | LLM                 |
| Day 8     | Mar 14 | Dev B    | Context window size testing                    | 1h        | LLM                 |
| Day 8     | Mar 14 | Dev B    | Prompt engineering (5+ templates)              | 1.5h      | LLM                 |
| Day 8     | Mar 14 | Dev B    | LLM provider decision document                 | 0.5h      | LLM                 |
| Day 11    | Mar 17 | Dev B    | Streaming chat (SSE) experiment                | 1.5h      | Optional Experiment |
| Day 11    | Mar 17 | Dev B    | Sentiment analysis experiment                  | 1.5h      | Optional Experiment |
| Day 11    | Mar 17 | Dev B    | Embedding search (pre-RAG) experiment          | 1.5h      | Optional Experiment |
| Day 11    | Mar 17 | Dev B    | LLM-generated SQL queries experiment           | 1h        | Optional Experiment |
| Day 11    | Mar 17 | Dev B    | Content summarization experiment               | 1h        | Optional Experiment |
| Day 11    | Mar 17 | Dev B    | Final experiment documentation                 | 1h        | Documentation       |
| **TOTAL** |        |          |                                                | **35.5h** |                     |

### R&D Hours by Category

| Category                          | Hours     | % of R&D | Purpose                                                       |
| --------------------------------- | --------- | -------- | ------------------------------------------------------------- |
| **Data Collection (Apify)**       | 7h        | 20%      | Twitter + Instagram actor testing, SDK, credits               |
| **Web Search (Google + Options)** | 7h        | 20%      | Google Custom Search, Apify Google Scraper, SerpAPI, News API |
| **Content Extraction**            | 1.5h      | 4%       | Extraction library quality testing                            |
| **LLM Provider Testing**          | 7h        | 20%      | Multiple LLM providers, context windows, prompts              |
| **Optional Data Experiments**     | 4h        | 11%      | Alternative extraction, Jina, Reddit, forums, PDFs            |
| **Optional AI Experiments**       | 6.5h      | 18%      | Streaming, sentiment, RAG, SQL agent, summarization           |
| **Documentation**                 | 2.5h      | 7%       | Experiment results, decisions, comparisons                    |
| **TOTAL**                         | **35.5h** | **100%** | **~22% of total project effort**                              |

---

## Complete API Endpoint Summary

### Auth Endpoints

| Method | Endpoint           | Description              | Auth        |
| ------ | ------------------ | ------------------------ | ----------- |
| POST   | `/api/auth/signup` | Register new user        | ❌ Public   |
| POST   | `/api/auth/login`  | Login, get JWT token     | ❌ Public   |
| GET    | `/api/auth/me`     | Get current user profile | ✅ Required |

### Project Endpoints

| Method | Endpoint             | Description                                   | Auth        |
| ------ | -------------------- | --------------------------------------------- | ----------- |
| POST   | `/api/projects`      | Create new project (triggers data collection) | ✅ Required |
| GET    | `/api/projects`      | List user's projects (paginated)              | ✅ Required |
| GET    | `/api/projects/{id}` | Get project details                           | ✅ Required |
| PUT    | `/api/projects/{id}` | Update project                                | ✅ Required |
| DELETE | `/api/projects/{id}` | Delete project and its data                   | ✅ Required |

### Data Endpoints

| Method | Endpoint                       | Description                                          | Auth        |
| ------ | ------------------------------ | ---------------------------------------------------- | ----------- |
| GET    | `/api/projects/{id}/data`      | Get collected data (paginated, filterable, sortable) | ✅ Required |
| GET    | `/api/projects/{id}/stats`     | Get data statistics and summaries                    | ✅ Required |
| GET    | `/api/projects/{id}/status`    | Get collection progress/status                       | ✅ Required |
| POST   | `/api/projects/{id}/recollect` | Re-trigger data collection                           | ✅ Required |

### Export Endpoints

| Method | Endpoint                         | Description           | Auth        |
| ------ | -------------------------------- | --------------------- | ----------- |
| GET    | `/api/projects/{id}/export/csv`  | Download data as CSV  | ✅ Required |
| GET    | `/api/projects/{id}/export/json` | Download data as JSON | ✅ Required |

### Chat Endpoints

| Method | Endpoint                               | Description                               | Auth        |
| ------ | -------------------------------------- | ----------------------------------------- | ----------- |
| POST   | `/api/projects/{id}/chat`              | Send message to chatbot, get LLM response | ✅ Required |
| POST   | `/api/projects/{id}/chat/new`          | Start new chat session                    | ✅ Required |
| GET    | `/api/projects/{id}/chat/history`      | List chat sessions                        | ✅ Required |
| GET    | `/api/projects/{id}/chat/{session_id}` | Get chat session messages                 | ✅ Required |
| DELETE | `/api/projects/{id}/chat/{session_id}` | Delete a chat session                     | ✅ Required |

### System Endpoints

| Method | Endpoint      | Description                         | Auth      |
| ------ | ------------- | ----------------------------------- | --------- |
| GET    | `/api/health` | Server status + configured services | ❌ Public |
| GET    | `/docs`       | Swagger UI (auto-generated)         | ❌ Public |

**Total Endpoints: 20**

---

## Optional Experiments Summary

These are additional features/integrations explored during R&D time. Not guaranteed for MVP delivery — results documented for future sprints.

### Web Data Pipeline Experiments (Day 6–7)

| #   | Experiment                                             | Day   | Effort              | Outcome Goal                                  |
| --- | ------------------------------------------------------ | ----- | ------------------- | --------------------------------------------- |
| E1  | **Apify Google Search Scraper** (fallback)             | Day 6 | 2h test + 1.5h code | Fallback when Google API daily limit reached  |
| E2  | **Apify Web Scraper** for content extraction           | Day 6 | 1h test             | Compare with primary content extractor        |
| E3  | **SerpAPI** (Google SERP via third-party)              | Day 6 | 0.5h test           | Alternative Google results API                |
| E4  | **News-specific API** supplement                       | Day 6 | 1h test             | Supplement Google with news-focused source    |
| E5  | **Alternative content extraction** library             | Day 7 | 1h test             | Backup content extractor                      |
| E6  | **Jina Reader API**                                    | Day 7 | 0.5h test           | URL-to-text extraction as fallback            |
| E7  | **Reddit content** via `site:reddit.com` Google search | Day 7 | 0.5h test           | Capture Reddit discussions through Google     |
| E8  | **Forum content extraction** quality                   | Day 7 | 0.5h test           | Test extraction on StackOverflow, Quora, etc. |
| E9  | **PDF/document handling**                              | Day 7 | 0.5h test           | Handle non-HTML Google results                |

### LLM & AI Experiments (Day 11)

| #   | Experiment                     | Day    | Effort | Outcome Goal                                        |
| --- | ------------------------------ | ------ | ------ | --------------------------------------------------- |
| E10 | **Streaming chat (SSE)**       | Day 11 | 1.5h   | Real-time token-by-token response delivery          |
| E11 | **Sentiment analysis**         | Day 11 | 1.5h   | Auto-classify posts: positive/neutral/negative      |
| E12 | **Embedding search (pre-RAG)** | Day 11 | 1.5h   | Vector similarity for better chat context retrieval |
| E13 | **LLM-generated SQL**          | Day 11 | 1h     | Let LLM write SQL queries to answer user questions  |
| E14 | **Content summarization**      | Day 11 | 1h     | Pre-compute summaries to reduce chat token usage    |

---

## Web Data Collection — Method Comparison

| Method                          | Role         | Date Filter                    | Coverage                       | Notes                                    |
| ------------------------------- | ------------ | ------------------------------ | ------------------------------ | ---------------------------------------- |
| **Google Custom Search API**    | **PRIMARY**  | `dateRestrict`                 | All websites indexed by Google | Client-specified, 100 queries/day free   |
| **Apify Google Search Scraper** | **FALLBACK** | Supports time filtering        | Same Google results            | Uses Apify credits, no daily query limit |
| **Apify Web Scraper**           | OPTIONAL     | N/A (extracts from given URLs) | Any URL                        | Alternative content extraction method    |
| **SerpAPI**                     | EVALUATED    | `tbs` param                    | Google results                 | Third-party Google results API           |
| **News API**                    | EVALUATED    | `from`/`to` dates              | News sites only                | Supplement, not replacement for Google   |

### Why Google + Apify Fallback Is the Best Method

1. **Client requirement** — client explicitly asked for Google
2. **Maximum coverage** — Google indexes more websites than any other search engine
3. **Date filtering** — Google Custom Search supports `dateRestrict` parameter for time-based filtering
4. **Apify synergy** — we already use Apify for Twitter + Instagram, so using Apify's Google scraper as fallback costs no extra setup
5. **No daily limit concern** — when Google API's 100/day limit is reached, Apify Google scraper takes over seamlessly
6. **All site types covered** — news sites, blogs, forums, corporate sites, government sites, academic papers, Reddit, Quora — anything Google indexes
7. **Content extraction** — after finding URLs via Google, we extract full article text to get comprehensive data (not just search snippets)

---

## Risk Buffer

| Scenario                               | Impact | Mitigation                                         |
| -------------------------------------- | ------ | -------------------------------------------------- |
| Apify actor behavior differs from docs | Medium | Day 2 has 7h dedicated Apify R&D                   |
| Google API daily limit reached         | Low    | Apify Google Scraper fallback integrated (Day 6)   |
| LLM prompt needs multiple iterations   | Medium | Day 8 has 1.5h + Day 10 has 1.5h for prompt tuning |
| Content extraction fails on some URLs  | Low    | Retry logic + skip failed URLs + log errors        |
| Unforeseen bugs in data pipeline       | Medium | Day 12 has 3h bug fix buffer (shared)              |
| Client requests minor scope change     | Low    | Day 13 full buffer day                             |
| One engineer sick for a day            | Medium | Other engineer covers critical path                |

---

## Daily Progress Checkpoints

| Day | Date         | Checkpoint                                    | How to Verify                                       |
| --- | ------------ | --------------------------------------------- | --------------------------------------------------- |
| 1   | Mar 7 (Sat)  | Server starts, all models created             | Server runs, tables created                         |
| 2   | Mar 8 (Sun)  | Auth works, Apify actors tested               | Signup → Login → `/me` works; Apify R&D doc written |
| 3   | Mar 9 (Mon)  | CRUD works, Twitter collector works           | Create project + see tweets in DB                   |
| 4   | Mar 10 (Tue) | Data endpoints + Instagram collector          | Filter/paginate data + IG posts in DB               |
| 5   | Mar 11 (Wed) | Stats + Web collector (Google search)         | Stats endpoint returns data; web articles in DB     |
| 6   | Mar 12 (Thu) | Pipeline orchestrator + Apify Google fallback | Full pipeline runs; Apify Google fallback tested    |
| 7   | Mar 13 (Fri) | Full pipeline E2E + web experiments done      | All 3 platforms collect; experiments documented     |
| 8   | Mar 14 (Sat) | Chat models ready + LLM providers ranked      | Chat tables created; LLM comparison doc written     |
| 9   | Mar 15 (Sun) | Chat endpoint works + LLM responds            | Send message → get LLM response from DB data        |
| 10  | Mar 16 (Mon) | Chatbot tested + export works                 | 20+ questions answered; CSV/JSON download works     |
| 11  | Mar 17 (Tue) | Security + advanced experiments done          | Rate limiting on; 5 experiments documented          |
| 12  | Mar 18 (Wed) | All tests pass, docs complete                 | Full flow test passes; README accurate              |
| 13  | Mar 19 (Thu) | Client review                                 | Client can use API successfully                     |

---

## Effort Summary

| Metric                        | Value                                                                       |
| ----------------------------- | --------------------------------------------------------------------------- |
| **Total Development Days**    | 12 (Mar 7–18) + 1 buffer (Mar 19)                                           |
| **Engineers**                 | 2 (Dev A + Dev B)                                                           |
| **Total Effort**              | ~160 hours (across both engineers)                                          |
| **Dev A Hours**               | ~72 hours                                                                   |
| **Dev B Hours**               | ~88 hours                                                                   |
| **R&D Hours**                 | ~35.5 hours (22% of total)                                                  |
| **Optional Experiment Hours** | ~16.5 hours (10% of total)                                                  |
| **Core Feature Hours**        | ~108 hours (68% of total)                                                   |
| **API Endpoints**             | 20                                                                          |
| **Database Tables**           | 5 (Users, Projects, CollectedData, ChatSessions, ChatMessages)              |
| **Data Sources**              | 3 (Twitter via Apify, Instagram via Apify, Web via Google + Apify fallback) |
| **Web Search Options Tested** | 4 (Google Custom Search, Apify Google Scraper, SerpAPI, News API)           |
| **LLM Providers Tested**      | 3–4                                                                         |
| **Experiments Conducted**     | 14 (9 web/data pipeline + 5 AI/LLM)                                         |

---

> **Document Created:** March 6, 2026  
> **Last Updated:** March 6, 2026  
> **Project Start:** March 7, 2026 (Saturday)  
> **Project End:** March 18, 2026 (Wednesday)  
> **Buffer Day:** March 19, 2026 (Thursday)
