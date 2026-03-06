# TalkWatch MVP — Backend Task Plan (12 Days)

> **Total Client Timeline:** 13 days  
> **Development Days:** 12 days (1 day buffer kept for client review / unexpected issues)  
> **Team Size:** 2 Backend Engineers (Dev A, Dev B)  
> **Stack:** Python, FastAPI, SQLAlchemy, SQLite, Apify, DuckDuckGo, Trafilatura, LLM (OpenAI/Gemini)  
> **Scope:** Backend API only (no frontend, no deployment)  
> **Start Date:** March 7, 2026 (Saturday)  
> **End Date:** March 18, 2026 (Wednesday)  
> **Buffer Day:** March 19, 2026 (Thursday) — client review / hotfixes

---

## Summary Overview

| Phase | Days | Dates | Focus |
|-------|------|-------|-------|
| Phase 1 | Day 1–2 | Mar 7–8 | Project Setup, Auth & User Management |
| Phase 2 | Day 3–4 | Mar 9–10 | Project CRUD, Data Models & Endpoints |
| Phase 3 | Day 5–7 | Mar 11–13 | Data Collectors (Twitter, Instagram, Web) + R&D |
| Phase 4 | Day 8 | Mar 14 | Data Pipeline Orchestrator + Optional Experiments |
| Phase 5 | Day 9–10 | Mar 15–16 | R&D + LLM Chatbot Implementation |
| Phase 6 | Day 11 | Mar 17 | Data Export, Filtering, Experiments & Polish |
| Phase 7 | Day 12 | Mar 18 | Testing, Bug Fixes & Documentation |
| Buffer | Day 13 | Mar 19 | Client review, hotfixes, scope adjustments |

---

## Team Allocation Strategy

| Engineer | Primary Responsibility | Secondary |
|----------|----------------------|-----------|
| **Dev A** | Auth, Project CRUD, Data endpoints, Export, Pipeline orchestrator | Testing, docs |
| **Dev B** | All 3 data collectors, R&D (APIs, scraping, LLM), Chatbot | Optional experiments |

### Parallel Work Calendar

```
         Dev A                              Dev B
Day 1  │ Project setup, config, DB        │ Models, schemas, security utils
Day 2  │ Auth endpoints, error handling    │ R&D: Apify actors (Twitter + IG testing)
Day 3  │ Project model + CRUD endpoints   │ Twitter collector (Apify)
Day 4  │ CollectedData model + endpoints  │ Instagram collector (Apify)
Day 5  │ Stats endpoint, status tracking  │ Web collector (DDG + Trafilatura)
Day 6  │ Pipeline orchestrator            │ R&D: Google CSE, NewsAPI, Brave, Bing
Day 7  │ Background tasks, logging        │ R&D: Optional data experiments + integration
Day 8  │ E2E pipeline testing + fixes     │ R&D: LLM providers (OpenAI/Gemini/Groq/Ollama)
Day 9  │ Chat models, schemas, endpoints  │ LLM service, context builder, prompt design
Day 10 │ CSV/JSON export, adv. filtering  │ Chatbot implementation + testing
Day 11 │ Rate limiting, security, polish  │ R&D: Streaming, RAG experiment, sentiment
Day 12 │ Integration testing, bug fixes   │ Documentation, final testing, handover
```

---

## Day-by-Day Task Breakdown

---

### DAY 1 — Saturday, March 7 — Project Setup & Foundation

#### Dev A — Project Structure & Configuration

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 1.A1 | Project folder structure | Create `backend/app/` directory structure: `models/`, `schemas/`, `routers/`, `services/`, `utils/` | 0.5h | 🔴 Critical |
| 1.A2 | Virtual environment setup | Create Python venv, install base dependencies (FastAPI, uvicorn, SQLAlchemy, etc.) | 0.5h | 🔴 Critical |
| 1.A3 | Configuration module | `config.py` — Pydantic Settings, load from `.env` file (DB URL, JWT secret, all API keys for Twitter, IG, Web, LLM) | 1h | 🔴 Critical |
| 1.A4 | Database setup | `database.py` — Async SQLAlchemy engine, session factory, `init_db()` for table creation, `get_db()` dependency | 1h | 🔴 Critical |
| 1.A5 | FastAPI app entry point | `main.py` — App instance, CORS middleware, lifespan (DB init), router includes, health check endpoint | 0.5h | 🔴 Critical |
| 1.A6 | `.env.example` file | Document all required + optional environment variables with descriptions and example values | 0.5h | 🟡 Important |
| 1.A7 | `requirements.txt` | Finalize and lock all Python dependencies with pinned versions | 0.5h | 🟡 Important |
| 1.A8 | Git setup | `.gitignore`, initial commit, push to repo | 0.5h | 🟡 Important |

#### Dev B — Models, Schemas & Security

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 1.B1 | User model | `models/user.py` — User table (id UUID, email, username, hashed_password, is_active, created_at) | 1h | 🔴 Critical |
| 1.B2 | Project model | `models/project.py` — Project table (id, user_id FK, name, description, keywords JSON, start_date, end_date, platforms JSON, status enum, timestamps) | 1h | 🔴 Critical |
| 1.B3 | CollectedData model | `models/collected_data.py` — Unified data table (platform, platform_post_id, text, url, media_urls, author info, engagement metrics, hashtags, mentions, language, matched_keyword, timestamps) | 1h | 🔴 Critical |
| 1.B4 | User schemas | `schemas/user.py` — UserCreate, UserLogin, UserResponse, TokenResponse (Pydantic v2) | 0.5h | 🔴 Critical |
| 1.B5 | Project schemas | `schemas/project.py` — ProjectCreate, ProjectUpdate, ProjectResponse, ProjectListResponse. Validate: allowed platforms = `["twitter", "instagram", "web"]`, keywords non-empty, date range valid | 1h | 🔴 Critical |
| 1.B6 | CollectedData schemas | `schemas/collected_data.py` — DataResponse, DataListResponse, DataFilterParams (platform, keyword, date range, sort, pagination) | 0.5h | 🔴 Critical |
| 1.B7 | Security utilities | `utils/security.py` — password hashing (bcrypt), JWT token create/verify, `get_current_user` dependency | 1.5h | 🔴 Critical |

**Day 1 Total: Dev A ~5.5h + Dev B ~6.5h = 12 hours**  
**Day 1 Deliverable:** Project structure ready, all models + schemas defined, database initializes, security utils working

---

### DAY 2 — Sunday, March 8 — Auth Endpoints + Twitter R&D

#### Dev A — Authentication Endpoints

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 2.A1 | Signup endpoint | `POST /api/auth/signup` — validate input, check duplicate email/username, hash password, create user, return token | 1.5h | 🔴 Critical |
| 2.A2 | Login endpoint | `POST /api/auth/login` — verify email + password, return JWT access token | 1h | 🔴 Critical |
| 2.A3 | Get current user endpoint | `GET /api/auth/me` — return authenticated user profile (requires Bearer token) | 0.5h | 🔴 Critical |
| 2.A4 | Auth middleware testing | Test all auth flows manually: signup → login → access protected route → invalid token → expired token | 1h | 🔴 Critical |
| 2.A5 | Error handling setup | Global exception handlers: 401 Unauthorized, 404 Not Found, 422 Validation Error, 500 Internal Error | 1h | 🟡 Important |
| 2.A6 | README.md | Basic setup instructions (how to install, configure, run the server) | 1h | 🟢 Nice |

#### Dev B — R&D: Apify Actors (Twitter + Instagram)

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 2.B1 | R&D: Apify account setup | Create Apify free account, get API token, explore Console UI, understand credit system and limits | 0.5h | 🔴 Critical |
| 2.B2 | R&D: Twitter Scraper actor | Test `apify/twitter-scraper` via Apify Console: try different `searchTerms`, `searchMode` (live/top), `maxTweets`. Document all output fields, note edge cases | 2h | 🔴 Critical |
| 2.B3 | R&D: Instagram Hashtag actor | Test `apify/instagram-hashtag-scraper` via Console: try hashtag inputs, `resultsLimit`, `resultsType`. Document output fields, understand timestamp format | 2h | 🔴 Critical |
| 2.B4 | R&D: Alternative Instagram actors | Test `apify/instagram-scraper` (full version) — compare output quality, fields, cost with hashtag scraper. Document pros/cons | 1h | 🟡 Important |
| 2.B5 | R&D: Apify Python SDK | Test `apify-client` Python library: actor call, dataset iteration, error handling, timeout settings. Write test script | 1h | 🔴 Critical |
| 2.B6 | R&D: Apify credit consumption | Run 3-4 test scrapes, record actual credit usage per run (vs documented). Estimate monthly capacity on free tier | 0.5h | 🟡 Important |

**Day 2 Total: Dev A ~6h + Dev B ~7h = 13 hours**  
**Day 2 Deliverable:** Full auth system working, Apify actors thoroughly tested and documented

---

### DAY 3 — Monday, March 9 — Project CRUD + Twitter Collector

#### Dev A — Project CRUD Endpoints

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 3.A1 | Create project endpoint | `POST /api/projects` — authenticated, validate input, save to DB, return project | 1h | 🔴 Critical |
| 3.A2 | List projects endpoint | `GET /api/projects` — list all projects for current user (paginated: skip, limit) | 1h | 🔴 Critical |
| 3.A3 | Get single project | `GET /api/projects/{id}` — return project details + collection status + data counts per platform | 1h | 🔴 Critical |
| 3.A4 | Update project endpoint | `PUT /api/projects/{id}` — update name, description (only owner can update) | 1h | 🟡 Important |
| 3.A5 | Delete project endpoint | `DELETE /api/projects/{id}` — cascade delete: remove all collected data + chat sessions + messages for the project | 1h | 🟡 Important |
| 3.A6 | Project CRUD testing | Test all endpoints: create, list, get, update, delete. Verify owner-only access, validation errors | 1h | 🔴 Critical |

#### Dev B — Twitter/X Data Collector

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 3.B1 | Twitter collector service | `services/twitter_collector.py` — `TwitterCollector` class with `collect()` method. Uses `apify-client` to call `apify/twitter-scraper` actor with project keywords | 2h | 🔴 Critical |
| 3.B2 | Keyword → search terms mapping | Convert user keywords to Twitter search format: handle phrases (wrap in quotes), hashtags (keep as-is), combine multiple keywords | 0.5h | 🔴 Critical |
| 3.B3 | Data normalization | Map Apify output fields (id, text, likeCount, retweetCount, replyCount, viewCount, author.userName, author.followers, createdAt, hashtags, etc.) → unified `CollectedData` schema | 1.5h | 🔴 Critical |
| 3.B4 | Date filtering | Filter results: only keep tweets where `createdAt` falls within user's project timeframe (start_date → end_date) | 0.5h | 🔴 Critical |
| 3.B5 | Deduplication | Check `platform_post_id` (tweet ID) doesn't already exist in DB for this project before inserting | 0.5h | 🟡 Important |
| 3.B6 | Error handling & retry | Handle: Apify API errors, timeout, empty results, actor run failures. Add retry logic (3 attempts with exponential backoff) | 1h | 🟡 Important |
| 3.B7 | Testing with real data | Run collector with 2-3 test keywords, verify data stored correctly in DB, check all fields populated | 1h | 🔴 Critical |

**Day 3 Total: Dev A ~6h + Dev B ~7h = 13 hours**  
**Day 3 Deliverable:** Full project CRUD working, Twitter collector working end-to-end

---

### DAY 4 — Tuesday, March 10 — Data Endpoints + Instagram Collector

#### Dev A — Data Retrieval Endpoints

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 4.A1 | Get collected data endpoint | `GET /api/projects/{id}/data` — paginated list with filtering (by platform, keyword, date range) and sorting (by date, likes, comments) | 2h | 🔴 Critical |
| 4.A2 | Data statistics endpoint | `GET /api/projects/{id}/stats` — return: total items, items per platform, items per keyword, date distribution, top authors, engagement totals, averages | 2h | 🟡 Important |
| 4.A3 | Collection status endpoint | `GET /api/projects/{id}/status` — return collection progress (pending/collecting/completed/failed, counts per platform, errors) | 1h | 🟡 Important |
| 4.A4 | Re-collect endpoint | `POST /api/projects/{id}/recollect` — trigger data collection again (guard against concurrent collection) | 0.5h | 🟡 Important |
| 4.A5 | Data endpoints testing | Test all data endpoints with Twitter-collected data from Day 3. Verify filters, pagination, sorting work correctly | 1h | 🔴 Critical |

#### Dev B — Instagram Data Collector

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 4.B1 | Instagram collector service | `services/instagram_collector.py` — `InstagramCollector` class using `apify/instagram-hashtag-scraper` actor | 2h | 🔴 Critical |
| 4.B2 | Keyword → hashtag conversion | Convert user keywords to Instagram hashtag format: `"artificial intelligence"` → `"artificialintelligence"`, `"#AI"` → `"AI"`, strip spaces and special chars | 1h | 🔴 Critical |
| 4.B3 | Data normalization | Map Apify IG fields (caption, likesCount, commentsCount, ownerUsername, timestamp, displayUrl, shortCode, etc.) to unified schema | 1.5h | 🔴 Critical |
| 4.B4 | Date filtering | Convert Unix `timestamp` → datetime, filter by project timeframe (start_date → end_date) | 0.5h | 🔴 Critical |
| 4.B5 | Deduplication + error handling | Check IG post ID doesn't exist already. Handle: actor failures, empty results, private posts, rate limits | 0.5h | 🟡 Important |
| 4.B6 | Testing with real data | Run collector with 2-3 hashtags, verify data stored correctly, all fields populated, dates filtered | 1h | 🔴 Critical |

**Day 4 Total: Dev A ~6.5h + Dev B ~6.5h = 13 hours**  
**Day 4 Deliverable:** Data endpoints working with filters/pagination, Instagram collector working end-to-end

---

### DAY 5 — Wednesday, March 11 — Stats + Web Collector (Part 1)

#### Dev A — Stats & Status Tracking Enhancement

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 5.A1 | Enhanced stats endpoint | Improve `/stats`: top 10 posts by likes, top 5 authors by follower count, daily distribution (chart-ready data), engagement rate averages | 2h | 🟡 Important |
| 5.A2 | Collection status model | Add `CollectionLog` model: track per-platform collection results (platform, items_found, items_stored, errors, duration, collected_at) for each collection run | 1.5h | 🟡 Important |
| 5.A3 | Status endpoint enhancement | Return detailed per-platform status with counts, errors, last collection time, duration | 1h | 🟡 Important |
| 5.A4 | Data count by keyword | Endpoint or query param to see how many items matched each keyword (helps user refine keywords) | 1h | 🟡 Important |
| 5.A5 | Code review + fixes | Review Dev B's Twitter + Instagram collectors, check normalization accuracy, suggest improvements | 1h | 🟡 Important |

#### Dev B — Web Browsing Collector (Part 1: Search Layer)

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 5.B1 | R&D: DuckDuckGo library | Test `duckduckgo-search` library: `ddgs.text()` for web, `ddgs.news()` for news, `timelimit` param, result format, rate limits, error modes | 1.5h | 🔴 Critical |
| 5.B2 | R&D: Trafilatura extraction | Test `trafilatura` with 10+ diverse URLs: news articles (CNN, BBC), blogs (Medium, WordPress), forums (Reddit). Measure extraction quality, failure rate, speed | 1.5h | 🔴 Critical |
| 5.B3 | DuckDuckGo searcher class | `DuckDuckGoSearcher` in `services/web_collector.py` — search by keyword with time filter, return URLs + snippets for both web and news results | 1.5h | 🔴 Critical |
| 5.B4 | Content extraction class | `ContentExtractor` using Trafilatura: download URL → extract main text + metadata (title, author, date, language). 15-sec timeout per URL, batch processing with 1-sec delays | 1.5h | 🔴 Critical |
| 5.B5 | URL deduplication & filtering | Normalize URLs (lowercase, strip tracking params like utm_*), remove duplicates, filter out social media URLs (twitter.com, instagram.com, facebook.com) | 0.5h | 🟡 Important |

**Day 5 Total: Dev A ~6.5h + Dev B ~6.5h = 13 hours**  
**Day 5 Deliverable:** Enhanced stats, status tracking, DuckDuckGo + Trafilatura working

---

### DAY 6 — Thursday, March 12 — Pipeline Orchestrator + Web R&D

#### Dev A — Data Pipeline Orchestrator

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 6.A1 | Data collector orchestrator | `services/data_collector.py` — Main `collect_data_for_project()` function: loads project, determines platforms, calls correct collectors, updates status | 2h | 🔴 Critical |
| 6.A2 | Background task integration | Wire orchestrator to FastAPI `BackgroundTasks`: project create → trigger collection. Handle: already collecting, re-collect requests | 1h | 🔴 Critical |
| 6.A3 | Error isolation | If one platform collector fails, others should still complete. Store partial results + error messages per platform | 1h | 🟡 Important |
| 6.A4 | Collection logging | Add structured logging throughout the pipeline: start/end times, items collected per platform, errors encountered, total duration | 1h | 🟡 Important |
| 6.A5 | Pipeline integration test | Create a project with all 3 platforms + 2 keywords → verify all collectors run → check data in DB → verify status updates | 1.5h | 🔴 Critical |

#### Dev B — R&D: Optional Web Search Engines & News APIs

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 6.B1 | R&D: Google Custom Search API | Set up Google Cloud project, enable Custom Search API, create Programmable Search Engine (search all web). Test API: query, dateRestrict param, result format, 100/day limit | 1.5h | 🟡 R&D |
| 6.B2 | R&D: NewsAPI.org | Register free key, test `/v2/everything` endpoint: query, from/to dates, language, sortBy, sources. Test result quality with 3-4 keywords | 1h | 🟡 R&D |
| 6.B3 | R&D: Brave Search API | Register free API key (2,000 queries/mo). Test: query, freshness param (`pd`, `pw`, `pm`), result format. Compare quality with DuckDuckGo | 1h | 🟡 R&D |
| 6.B4 | R&D: Bing Web Search API | Set up Azure Cognitive Services key (1,000 free/mo). Test: query, freshness param, count, result format | 1h | 🟡 R&D |
| 6.B5 | R&D: SerpAPI (Google SERP) | Register free account (100 searches/mo). Test Google search results API: query, date filters (tbs param), result quality | 0.5h | 🟢 Optional R&D |
| 6.B6 | Google CSE integration | `GoogleSearcher` class: call Google Custom Search API with `dateRestrict`. Only activates if `GOOGLE_API_KEY` + `GOOGLE_CSE_ID` are in .env | 1h | 🟡 Important |
| 6.B7 | NewsAPI integration | `NewsAPISearcher` class: call `/v2/everything` with `from`/`to` dates. Only activates if `NEWS_API_KEY` is in .env | 0.5h | 🟡 Important |

**Day 6 Total: Dev A ~6.5h + Dev B ~6.5h = 13 hours**  
**Day 6 Deliverable:** Pipeline orchestrator complete, 4 additional search APIs tested, Google + NewsAPI integrated

---

### DAY 7 — Friday, March 13 — Web Collector Finalization + Optional Experiments

#### Dev A — Background Task Hardening & Collection Features

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 7.A1 | Concurrent collection guard | Prevent multiple collections for same project running simultaneously (lock mechanism via status field) | 1h | 🟡 Important |
| 7.A2 | Apify credit monitoring | Track Apify credit usage per run, log warning if approaching free tier limit, expose in status endpoint | 0.5h | 🟢 Nice |
| 7.A3 | Collection scheduling (optional) | Add ability to schedule re-collection at intervals (daily/weekly) — store schedule config in project, background check | 1.5h | 🟢 Optional |
| 7.A4 | Web collector full integration | Integrate Dev B's WebBrowsingCollector into the pipeline orchestrator, test end-to-end with all 3 platforms | 1.5h | 🔴 Critical |
| 7.A5 | Full pipeline E2E test | Create project (all 3 platforms, 3 keywords, 7-day range) → wait for collection → verify data → check stats → check status | 1.5h | 🔴 Critical |

#### Dev B — Optional Data Pipeline Experiments

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 7.B1 | R&D: Brave Search integration | `BraveSearcher` class: query Brave Search API with freshness filter. Only activates if `BRAVE_API_KEY` is in .env | 1h | 🟢 Optional |
| 7.B2 | R&D: Bing Search integration | `BingSearcher` class: query Bing Web Search API with freshness filter. Only activates if `BING_API_KEY` is in .env | 1h | 🟢 Optional |
| 7.B3 | R&D: newspaper3k vs Trafilatura | Test `newspaper3k` content extraction with same 10 URLs used for Trafilatura. Compare: speed, accuracy, metadata quality, failure rate. Document results | 1h | 🟢 Optional R&D |
| 7.B4 | R&D: Jina Reader API | Test `r.jina.ai/{url}` for content extraction as fallback. Compare with Trafilatura: speed, quality, rate limits (free tier) | 0.5h | 🟢 Optional R&D |
| 7.B5 | R&D: GNews API | Test GNews API (100 free/day) as alternative to NewsAPI. Compare: source coverage, result quality, date filtering | 0.5h | 🟢 Optional R&D |
| 7.B6 | R&D: Reddit search (via DuckDuckGo) | Experiment: search DuckDuckGo with `site:reddit.com {keyword}` to capture Reddit discussions. Test extraction quality for Reddit posts | 0.5h | 🟢 Optional R&D |
| 7.B7 | R&D results documentation | Write up findings from all experiments: what worked, what didn't, recommended priority for future integration | 1h | 🟡 Important |
| 7.B8 | Web collector finalization | Finalize `WebBrowsingCollector` orchestrator: combine DuckDuckGo + optional (Google/NewsAPI/Brave/Bing), deduplicate URLs, batch extract, normalize, store | 1h | 🔴 Critical |

**Day 7 Total: Dev A ~6h + Dev B ~6.5h = 12.5 hours**  
**Day 7 Deliverable:** All 3 collectors integrated in pipeline, 6 optional experiments documented, full E2E test passing

---

### DAY 8 — Saturday, March 14 — Pipeline Polish + LLM R&D

#### Dev A — Pipeline Polish & Edge Cases

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 8.A1 | Empty results handling | Handle gracefully: no tweets found, no IG posts, no web articles. Return meaningful status messages | 0.5h | 🟡 Important |
| 8.A2 | Large dataset handling | Test with 500+ items per platform. Verify: insert performance, pagination speed, stats accuracy, memory usage | 1h | 🟡 Important |
| 8.A3 | Data quality validation | Add validation before DB insert: text length > 10 chars, valid URL format, valid date, platform_post_id not empty | 1h | 🟡 Important |
| 8.A4 | Keyword matching accuracy | Verify matched_keyword field is correct for all platforms. Test multi-keyword projects | 0.5h | 🟡 Important |
| 8.A5 | Chat models & schemas | `models/chat.py` — ChatSession table (id, project_id, user_id, title, created_at). ChatMessage table (id, session_id, role, content, tokens_used, created_at) | 1h | 🔴 Critical |
| 8.A6 | Chat schemas | `schemas/chat.py` — ChatRequest (message, session_id?), ChatResponse (reply, session_id, tokens_used), ChatHistoryResponse, ChatSessionResponse | 0.5h | 🔴 Critical |
| 8.A7 | Chat router skeleton | `routers/chat.py` — Define all chat endpoints with placeholder logic (POST chat, GET history, GET session messages, DELETE session) | 1h | 🔴 Critical |

#### Dev B — R&D: LLM Providers (In-Depth)

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 8.B1 | R&D: OpenAI GPT-4o-mini | Set up API key, test chat completion: system prompt + user message. Measure: response quality, latency, token count, cost. Test with sample data context | 1.5h | 🔴 Critical R&D |
| 8.B2 | R&D: Google Gemini 2.0 Flash | Set up API key (free tier), test generate_content: system instruction + user prompt. Measure: quality, latency. Compare with OpenAI side-by-side | 1.5h | 🔴 Critical R&D |
| 8.B3 | R&D: Groq (Llama 3.3 70B) | Set up API key (free tier), test chat completion. Measure: quality, latency (should be fastest). Note: OpenAI-compatible API format | 1h | 🟡 Important R&D |
| 8.B4 | R&D: Ollama (local LLM) | Install Ollama, pull Llama 3.1 8B model, test local inference. Measure: quality (lower), latency (depends on HW), zero cost | 1h | 🟢 Optional R&D |
| 8.B5 | R&D: Context window testing | Test each provider with varying context sizes: 1K, 5K, 10K, 20K tokens of DB data. Check when quality degrades, cost impact | 1h | 🔴 Critical R&D |
| 8.B6 | R&D: Prompt engineering | Design and iterate on system prompt: test with 5+ different prompt templates, compare answer quality, grounding accuracy (does it hallucinate or stick to data?) | 1.5h | 🔴 Critical R&D |
| 8.B7 | LLM provider decision document | Write up comparison results: quality ranking, cost ranking, latency ranking. Recommend primary + fallback provider | 0.5h | 🔴 Critical |

**Day 8 Total: Dev A ~5.5h + Dev B ~8h = 13.5 hours**  
**Day 8 Deliverable:** Pipeline edge cases handled, chat models ready, LLM providers thoroughly tested and ranked

---

### DAY 9 — Sunday, March 15 — LLM Service + Chat Implementation (Part 1)

#### Dev A — Chat Endpoints Implementation

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 9.A1 | Chat endpoint | `POST /api/projects/{id}/chat` — receive user message, create/resume session, call LLM service, save messages, return response | 2h | 🔴 Critical |
| 9.A2 | Chat history endpoint | `GET /api/projects/{id}/chat/history` — list all chat sessions for a project (paginated) | 0.5h | 🟡 Important |
| 9.A3 | Chat session messages | `GET /api/projects/{id}/chat/{session_id}` — get all messages for a specific session | 0.5h | 🟡 Important |
| 9.A4 | Delete chat session | `DELETE /api/projects/{id}/chat/{session_id}` — delete session and all its messages | 0.5h | 🟡 Important |
| 9.A5 | New chat session | `POST /api/projects/{id}/chat/new` — explicitly create new session (vs auto-create) | 0.5h | 🟢 Nice |
| 9.A6 | Chat conversation context | Send last N messages (default 10) as conversation history to LLM so it remembers previous questions in the session | 1h | 🟡 Important |
| 9.A7 | Chat endpoint testing | Test: first message (new session), follow-up messages, multiple sessions, invalid project ID, empty message | 1h | 🔴 Critical |

#### Dev B — LLM Service & Context Builder

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 9.B1 | LLM service | `services/llm_service.py` — Unified LLM client wrapper: support OpenAI, Gemini, Groq (all via OpenAI-compatible interface). Config: provider, model, API key, temperature, max tokens | 2h | 🔴 Critical |
| 9.B2 | Provider fallback chain | If primary LLM fails (rate limit, API error), automatically try fallback provider. Log which provider was used | 1h | 🟡 Important |
| 9.B3 | Context builder | `services/chat_context.py` — Query DB to build LLM context: fetch project stats summary + relevant collected data. Format as structured text for system prompt | 2h | 🔴 Critical |
| 9.B4 | Keyword extraction | Extract key terms from user's question → use for targeted DB query to only include relevant data in LLM context (saves tokens) | 1h | 🟡 Important |
| 9.B5 | System prompt template | Finalize system prompt: role definition, data grounding instruction, "I don't know" handling, citation format, response style | 1h | 🔴 Critical |

**Day 9 Total: Dev A ~6h + Dev B ~7h = 13 hours**  
**Day 9 Deliverable:** Chat endpoints working, LLM service with multi-provider support, context builder querying DB data

---

### DAY 10 — Monday, March 16 — Chatbot Finalization + Export

#### Dev A — Export & Advanced Filtering

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 10.A1 | CSV export endpoint | `GET /api/projects/{id}/export/csv` — export collected data as downloadable CSV (respects filter query params) | 1.5h | 🟡 Important |
| 10.A2 | JSON export endpoint | `GET /api/projects/{id}/export/json` — export as JSON file download | 0.5h | 🟡 Important |
| 10.A3 | Advanced filtering | Enhance data filters: min_likes, min_comments, language, author, text search (LIKE query), has_media | 1.5h | 🟡 Important |
| 10.A4 | Sorting options | Sort by: date (newest/oldest), likes (highest), comments (highest), shares (highest), views (highest) | 0.5h | 🟡 Important |
| 10.A5 | Enhanced stats endpoint | Add: engagement rate averages, top 10 posts by likes, top 5 authors by follower count, daily distribution array (for charts) | 1.5h | 🟡 Important |
| 10.A6 | Export testing | Test CSV/JSON export with various filters applied, verify file format, character encoding (UTF-8), large dataset export | 1h | 🟡 Important |

#### Dev B — Chatbot Finalization & Testing

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 10.B1 | Token management | Count tokens before sending to LLM (use `tiktoken` for OpenAI). If context > limit: truncate, prioritize relevant data, use summarized stats | 1.5h | 🟡 Important |
| 10.B2 | Chat with real data | Wire chatbot to real project data: test factual questions, verify answers cite actual posts, test all question types (summary, platform-specific, keyword-specific, top content) | 2h | 🔴 Critical |
| 10.B3 | Edge case handling | Test: empty project (no data), unrelated questions ("What's the weather?"), very long questions, special characters, non-English data | 1h | 🟡 Important |
| 10.B4 | Response quality tuning | Adjust system prompt, temperature, max_tokens based on real test results. Iterate until answers are consistently grounded in data | 1.5h | 🔴 Critical |
| 10.B5 | Token usage tracking | Log token usage per chat message (input + output). Store in ChatMessage record for monitoring/billing awareness | 0.5h | 🟢 Nice |
| 10.B6 | Chatbot documentation | Document: supported question types, response format, limitations, token costs, LLM provider config | 0.5h | 🟡 Important |

**Day 10 Total: Dev A ~6.5h + Dev B ~7h = 13.5 hours**  
**Day 10 Deliverable:** Working chatbot answering from DB data, export endpoints, advanced filtering

---

### DAY 11 — Tuesday, March 17 — Security, Polish + Optional Experiments

#### Dev A — Security & API Polish

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 11.A1 | API rate limiting | Add rate limiting using `slowapi`: 100 req/min per user for regular endpoints, 20 req/min for chat (LLM cost protection) | 1h | 🟡 Important |
| 11.A2 | Input sanitization | Review all endpoints: SQL injection safety (SQLAlchemy parameterized), XSS in text fields, path traversal in export, validate UUIDs | 1h | 🟡 Important |
| 11.A3 | Config validation on startup | Validate required API keys present, DB connectable, warn if optional keys missing (Google, NewsAPI, Brave, Bing). Log clear startup summary | 0.5h | 🟢 Nice |
| 11.A4 | CORS configuration | Review CORS settings: restrict origins for production, allow all for dev. Document in config | 0.5h | 🟡 Important |
| 11.A5 | Pagination consistency | Ensure all list endpoints use consistent pagination (skip, limit, total_count in response) | 0.5h | 🟡 Important |
| 11.A6 | Error response consistency | Ensure all errors return consistent format: `{"detail": "message", "error_code": "CODE"}` | 0.5h | 🟡 Important |
| 11.A7 | Health check endpoint | `GET /api/health` — return server status, DB connection status, configured services (which API keys are set) | 0.5h | 🟢 Nice |
| 11.A8 | Code review Dev B's chatbot | Review LLM service, context builder, chat endpoints. Check: error handling, token limits, prompt injection prevention | 1h | 🟡 Important |

#### Dev B — Optional Advanced Experiments

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 11.B1 | R&D: Streaming chat response | Implement SSE (Server-Sent Events) endpoint `POST /api/projects/{id}/chat/stream` for real-time token-by-token LLM response. Test with OpenAI and Gemini | 1.5h | 🟢 Optional |
| 11.B2 | R&D: Basic sentiment analysis | Experiment: use LLM to classify collected posts as positive/neutral/negative. Add `sentiment` field to CollectedData. Test accuracy | 1.5h | 🟢 Optional R&D |
| 11.B3 | R&D: Embedding-based search (pre-RAG) | Experiment: use OpenAI `text-embedding-3-small` or Sentence Transformers to embed collected data. Test cosine similarity search for chat context retrieval. Compare quality vs keyword-based SQL LIKE | 1.5h | 🟢 Optional R&D |
| 11.B4 | R&D: LLM-generated SQL queries | Experiment: instead of keyword extraction, let LLM generate SQL queries against our schema to answer user questions. Test with 5-10 questions, measure accuracy | 1h | 🟢 Optional R&D |
| 11.B5 | R&D: Content summarization | Experiment: batch-summarize collected data (group by keyword/platform/day) using LLM. Pre-compute summaries to reduce real-time token usage in chat | 1h | 🟢 Optional R&D |
| 11.B6 | Experiments documentation | Write up all experiment results: what worked, what's worth pursuing, recommended priority for v2 features | 1h | 🟡 Important |

**Day 11 Total: Dev A ~5.5h + Dev B ~7.5h = 13 hours**  
**Day 11 Deliverable:** API secured and polished, 5 optional experiments completed and documented

---

### DAY 12 — Wednesday, March 18 — Testing, Bug Fixes & Documentation

#### Dev A — Integration Testing & Bug Fixes

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 12.A1 | Full integration test | Test complete flow: signup → login → create project → wait for collection → view data → filter → export CSV → chat → check chat history | 2h | 🔴 Critical |
| 12.A2 | Edge case testing | Test: empty keywords, very long keywords, special characters, 10+ keywords, overlapping date ranges, concurrent projects, expired JWT, invalid UUIDs | 1.5h | 🔴 Critical |
| 12.A3 | Error scenario testing | Test: Apify down/timeout, DuckDuckGo blocked, LLM API error, invalid API keys, DB file locked, rate limit exceeded | 1h | 🟡 Important |
| 12.A4 | Bug fixes | Fix all bugs discovered (buffer: 2 hours expected) | 2h | 🔴 Critical |
| 12.A5 | Final handover checklist | Verify: all 20 endpoints working, all .env vars documented, requirements.txt complete, no hardcoded secrets, Swagger docs clean | 0.5h | 🔴 Critical |

#### Dev B — Documentation & Final Testing

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 12.B1 | API documentation | Review auto-generated Swagger/OpenAPI docs (`/docs`): add endpoint descriptions, request/response examples, error codes, tag grouping | 1.5h | 🟡 Important |
| 12.B2 | Final README update | Complete setup guide: prerequisites, installation steps, .env configuration (required vs optional keys), how to run, API overview, example curl commands, known limitations | 1.5h | 🟡 Important |
| 12.B3 | Code cleanup | Remove debug prints, unused imports, TODO comments. Add docstrings to all service classes and main functions. Consistent code style | 1h | 🟢 Nice |
| 12.B4 | Chatbot testing (final) | Run 20+ diverse chat questions against real data: verify accuracy, grounding, edge cases, error handling | 1h | 🔴 Critical |
| 12.B5 | Collector testing (final) | Re-test all 3 collectors with fresh keywords to verify they still work (Apify actors may have updated) | 1h | 🟡 Important |
| 12.B6 | Bug fix support | Help Dev A fix integration test bugs | 1h | 🔴 Critical |

**Day 12 Total: Dev A ~7h + Dev B ~7h = 14 hours**  
**Day 12 Deliverable:** Fully tested, documented, and handover-ready backend

---

### DAY 13 — Thursday, March 19 — Buffer Day (Client Review)

| # | Task | Owner | Description | Est. Hours |
|---|------|-------|-------------|-----------|
| 13.1 | Client walkthrough | Both | Demo the API to client: show all endpoints working in Swagger UI | 1h |
| 13.2 | Client feedback fixes | Both | Address any immediate client feedback or scope adjustments | 2-4h |
| 13.3 | Hotfixes | Both | Fix any critical bugs found during client review | 1-2h |
| 13.4 | Final handover | Both | Share repo access, .env configuration, API documentation | 0.5h |

**Day 13 is pure buffer — only used if needed.**

---

## R&D Time Summary

| Day | Date | Engineer | R&D Task | Hours | Category |
|-----|------|----------|----------|-------|----------|
| Day 2 | Mar 8 | Dev B | Apify account + Console setup | 0.5h | Platform Setup |
| Day 2 | Mar 8 | Dev B | Apify Twitter Scraper actor testing | 2h | Data Collection |
| Day 2 | Mar 8 | Dev B | Apify Instagram Hashtag Scraper testing | 2h | Data Collection |
| Day 2 | Mar 8 | Dev B | Alternative Instagram actors comparison | 1h | Data Collection |
| Day 2 | Mar 8 | Dev B | Apify Python SDK testing | 1h | Data Collection |
| Day 2 | Mar 8 | Dev B | Apify credit consumption analysis | 0.5h | Cost Analysis |
| Day 5 | Mar 11 | Dev B | DuckDuckGo `duckduckgo-search` library testing | 1.5h | Data Collection |
| Day 5 | Mar 11 | Dev B | Trafilatura extraction quality testing (10+ URLs) | 1.5h | Data Collection |
| Day 6 | Mar 12 | Dev B | Google Custom Search API setup + testing | 1.5h | Web Search |
| Day 6 | Mar 12 | Dev B | NewsAPI.org setup + testing | 1h | Web Search |
| Day 6 | Mar 12 | Dev B | Brave Search API setup + testing | 1h | Web Search |
| Day 6 | Mar 12 | Dev B | Bing Web Search API setup + testing | 1h | Web Search |
| Day 6 | Mar 12 | Dev B | SerpAPI (Google SERP) testing | 0.5h | Web Search |
| Day 7 | Mar 13 | Dev B | Brave Search integration code | 1h | Optional Experiment |
| Day 7 | Mar 13 | Dev B | Bing Search integration code | 1h | Optional Experiment |
| Day 7 | Mar 13 | Dev B | newspaper3k vs Trafilatura comparison | 1h | Optional Experiment |
| Day 7 | Mar 13 | Dev B | Jina Reader API testing | 0.5h | Optional Experiment |
| Day 7 | Mar 13 | Dev B | GNews API testing | 0.5h | Optional Experiment |
| Day 7 | Mar 13 | Dev B | Reddit search via DuckDuckGo experiment | 0.5h | Optional Experiment |
| Day 7 | Mar 13 | Dev B | Experiment results documentation | 1h | Documentation |
| Day 8 | Mar 14 | Dev B | OpenAI GPT-4o-mini testing | 1.5h | LLM |
| Day 8 | Mar 14 | Dev B | Google Gemini 2.0 Flash testing | 1.5h | LLM |
| Day 8 | Mar 14 | Dev B | Groq (Llama 3.3 70B) testing | 1h | LLM |
| Day 8 | Mar 14 | Dev B | Ollama local LLM testing | 1h | LLM |
| Day 8 | Mar 14 | Dev B | Context window size testing (1K–20K tokens) | 1h | LLM |
| Day 8 | Mar 14 | Dev B | Prompt engineering (5+ templates) | 1.5h | LLM |
| Day 8 | Mar 14 | Dev B | LLM provider decision document | 0.5h | LLM |
| Day 11 | Mar 17 | Dev B | Streaming chat (SSE) experiment | 1.5h | Optional Experiment |
| Day 11 | Mar 17 | Dev B | Sentiment analysis via LLM experiment | 1.5h | Optional Experiment |
| Day 11 | Mar 17 | Dev B | Embedding-based search (pre-RAG) experiment | 1.5h | Optional Experiment |
| Day 11 | Mar 17 | Dev B | LLM-generated SQL queries experiment | 1h | Optional Experiment |
| Day 11 | Mar 17 | Dev B | Content summarization via LLM experiment | 1h | Optional Experiment |
| Day 11 | Mar 17 | Dev B | Final experiment documentation | 1h | Documentation |
| **TOTAL** | | | | **35.5h** | |

### R&D Hours by Category

| Category | Hours | % of R&D | Purpose |
|----------|-------|----------|---------|
| **Data Collection (Apify)** | 7h | 20% | Twitter + Instagram actor testing, SDK, credits |
| **Web Search APIs** | 5h | 14% | DuckDuckGo, Google, NewsAPI, Brave, Bing, SerpAPI |
| **Content Extraction** | 1.5h | 4% | Trafilatura quality testing |
| **LLM Provider Testing** | 8h | 23% | OpenAI, Gemini, Groq, Ollama, context windows, prompts |
| **Optional Data Experiments** | 5.5h | 15% | Brave/Bing integration, newspaper3k, Jina, GNews, Reddit |
| **Optional AI Experiments** | 6.5h | 18% | Streaming, sentiment, RAG, SQL agent, summarization |
| **Documentation** | 2h | 6% | Experiment results, decisions, comparisons |
| **TOTAL** | **35.5h** | **100%** | **~22% of total project effort** |

---

## Complete API Endpoint Summary

### Auth Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/api/auth/signup` | Register new user | ❌ Public |
| POST | `/api/auth/login` | Login, get JWT token | ❌ Public |
| GET | `/api/auth/me` | Get current user profile | ✅ Required |

### Project Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/api/projects` | Create new project (triggers data collection) | ✅ Required |
| GET | `/api/projects` | List user's projects (paginated) | ✅ Required |
| GET | `/api/projects/{id}` | Get project details | ✅ Required |
| PUT | `/api/projects/{id}` | Update project name/description | ✅ Required |
| DELETE | `/api/projects/{id}` | Delete project and its data | ✅ Required |

### Data Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/projects/{id}/data` | Get collected data (paginated, filterable, sortable) | ✅ Required |
| GET | `/api/projects/{id}/stats` | Get data statistics and summaries | ✅ Required |
| GET | `/api/projects/{id}/status` | Get collection progress/status | ✅ Required |
| POST | `/api/projects/{id}/recollect` | Re-trigger data collection | ✅ Required |

### Export Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/projects/{id}/export/csv` | Download data as CSV | ✅ Required |
| GET | `/api/projects/{id}/export/json` | Download data as JSON | ✅ Required |

### Chat Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| POST | `/api/projects/{id}/chat` | Send message to chatbot, get LLM response | ✅ Required |
| POST | `/api/projects/{id}/chat/new` | Start new chat session | ✅ Required |
| GET | `/api/projects/{id}/chat/history` | List chat sessions | ✅ Required |
| GET | `/api/projects/{id}/chat/{session_id}` | Get chat session messages | ✅ Required |
| DELETE | `/api/projects/{id}/chat/{session_id}` | Delete a chat session | ✅ Required |

### System Endpoints

| Method | Endpoint | Description | Auth |
|--------|----------|-------------|------|
| GET | `/api/health` | Server status + configured services | ❌ Public |
| GET | `/docs` | Swagger UI (auto-generated) | ❌ Public |

**Total Endpoints: 20**

---

## Optional Experiments Summary

These are additional features/integrations explored during R&D time. Not guaranteed for MVP delivery — results documented for future sprints.

### Data Pipeline Experiments (Day 6–7)

| # | Experiment | Day | Effort | Outcome Goal |
|---|-----------|-----|--------|-------------|
| E1 | **Brave Search API** integration | Day 7 | 1h test + 1h code | Alternative search engine (2,000 free/mo) |
| E2 | **Bing Web Search API** integration | Day 7 | 1h test + 1h code | Alternative search engine (1,000 free/mo) |
| E3 | **SerpAPI** (Google SERP scraper) | Day 6 | 0.5h test | Paid Google results alternative (100 free/mo) |
| E4 | **newspaper3k** vs Trafilatura | Day 7 | 1h test | Alternative/fallback content extractor |
| E5 | **Jina Reader API** | Day 7 | 0.5h test | URL-to-markdown extraction as fallback |
| E6 | **GNews API** | Day 7 | 0.5h test | Alternative to NewsAPI (100 free/day) |
| E7 | **Reddit via DuckDuckGo** | Day 7 | 0.5h test | Capture Reddit discussions with `site:reddit.com` |

### LLM & AI Experiments (Day 11)

| # | Experiment | Day | Effort | Outcome Goal |
|---|-----------|-----|--------|-------------|
| E8 | **Streaming chat (SSE)** | Day 11 | 1.5h | Real-time token-by-token response delivery |
| E9 | **Sentiment analysis** | Day 11 | 1.5h | Auto-classify posts: positive/neutral/negative |
| E10 | **Embedding search (pre-RAG)** | Day 11 | 1.5h | Vector similarity for better chat context retrieval |
| E11 | **LLM-generated SQL** | Day 11 | 1h | Let LLM write SQL queries to answer user questions |
| E12 | **Content summarization** | Day 11 | 1h | Pre-compute summaries to reduce chat token usage |

### Web Search Engine Comparison (Expected Day 6 Output)

| Engine | Free Tier | Quality | Date Filter | API Key | Verdict |
|--------|-----------|---------|-------------|---------|---------|
| DuckDuckGo | Unlimited | ⭐⭐⭐⭐ | `timelimit` | None | ✅ PRIMARY |
| Google CSE | 100/day | ⭐⭐⭐⭐⭐ | `dateRestrict` | Required | ✅ SECONDARY |
| NewsAPI | 100/day | ⭐⭐⭐⭐ (news) | `from`/`to` | Required | ✅ SECONDARY |
| Brave | 2,000/mo | ⭐⭐⭐⭐ | `freshness` | Required | 🔬 EVALUATED |
| Bing | 1,000/mo | ⭐⭐⭐⭐ | `freshness` | Required | 🔬 EVALUATED |
| SerpAPI | 100/mo | ⭐⭐⭐⭐⭐ | `tbs` | Required | 🔬 EVALUATED |

---

## Dependencies (requirements.txt)

```
# Web Framework
fastapi==0.115.0
uvicorn[standard]==0.30.0

# Database
sqlalchemy[asyncio]==2.0.35
aiosqlite==0.20.0

# Authentication
passlib[bcrypt]==1.7.4
python-jose[cryptography]==3.3.0
python-multipart==0.0.12

# Configuration
pydantic-settings==2.5.0

# HTTP Client
httpx==0.27.0

# Data Collectors
apify-client==1.8.0
duckduckgo-search==7.0.1
trafilatura==1.12.2

# LLM (choose one or more)
openai==1.50.0             # For OpenAI GPT models
google-generativeai==0.8.0 # For Google Gemini models
# groq==0.11.0             # For Groq (Llama) — uncomment if using

# Token counting (for context management)
tiktoken==0.8.0

# Rate limiting
slowapi==0.1.9

# SSE streaming (optional)
sse-starlette==2.1.0
```

---

## Cost Analysis (Monthly)

### MVP Phase ($0 — All Free Tiers)

| Service | Monthly Cost | Limit |
|---------|-------------|-------|
| Apify (Twitter + Instagram) | $0 | $5 free credits |
| DuckDuckGo Search | $0 | Unlimited (be respectful) |
| Trafilatura | $0 | Open-source, unlimited |
| Google CSE (optional) | $0 | 100 queries/day |
| NewsAPI (optional) | $0 | 100 requests/day |
| Gemini 2.0 Flash (chat LLM) | $0 | 15 RPM free |
| Groq Llama 3.3 (chat LLM) | $0 | 30 RPM free |
| SQLite | $0 | File-based |
| **TOTAL** | **$0** | |

### Post-MVP (If Client Upgrades)

| Service | Monthly Cost |
|---------|-------------|
| Apify Starter | $49 |
| OpenAI GPT-4o-mini (chat) | ~$5-20 |
| NewsAPI Business | $449 |
| PostgreSQL (managed) | $15-25 |
| **TOTAL** | **$518-543** |

---

## Risk Buffer

| Scenario | Impact | Buffer |
|----------|--------|--------|
| Apify actor behavior differs from docs | Medium | Day 2 has 7h dedicated Apify R&D |
| LLM prompt needs multiple iterations | Medium | Day 8 has 1.5h + Day 10 has 1.5h for prompt tuning |
| DuckDuckGo rate limiting during testing | Low | Retry logic + delays |
| Unforeseen bugs in data pipeline | Medium | Day 12 has 3h bug fix buffer (shared) |
| Client requests minor scope change | Low | Day 13 full buffer day |
| One engineer sick for a day | Medium | Other engineer covers critical path |
| **Total buffer:** | | **Day 13 (full day) + 3h on Day 12 + 2 engineers can cover each other** |

---

## Daily Progress Checkpoints

| Day | Date | Checkpoint | How to Verify |
|-----|------|-----------|---------------|
| 1 | Mar 7 (Sat) | Server starts, all models created | `uvicorn app.main:app` runs, tables created |
| 2 | Mar 8 (Sun) | Auth works, Apify actors tested | Signup → Login → `/me` works; Apify R&D doc written |
| 3 | Mar 9 (Mon) | CRUD works, Twitter collector works | Create project + see tweets in DB |
| 4 | Mar 10 (Tue) | Data endpoints + Instagram collector | Filter/paginate data + IG posts in DB |
| 5 | Mar 11 (Wed) | Stats + Web collector (DuckDuckGo) | Stats endpoint returns data; web articles in DB |
| 6 | Mar 12 (Thu) | Pipeline orchestrator + web APIs tested | Full pipeline runs; Google/NewsAPI/Brave/Bing tested |
| 7 | Mar 13 (Fri) | Full pipeline E2E + experiments done | All 3 platforms collect; 6 experiments documented |
| 8 | Mar 14 (Sat) | Chat models ready + LLM providers ranked | Chat tables created; LLM comparison doc written |
| 9 | Mar 15 (Sun) | Chat endpoint works + LLM responds | Send message → get LLM response from DB data |
| 10 | Mar 16 (Mon) | Chatbot tested + export works | 20+ questions answered; CSV/JSON download works |
| 11 | Mar 17 (Tue) | Security + advanced experiments done | Rate limiting on; 5 experiments documented |
| 12 | Mar 18 (Wed) | All tests pass, docs complete | Full flow test passes; README accurate |
| 13 | Mar 19 (Thu) | Client review | Client can use API successfully |

---

## Effort Summary

| Metric | Value |
|--------|-------|
| **Total Development Days** | 12 (Mar 7–18) + 1 buffer (Mar 19) |
| **Engineers** | 2 (Dev A + Dev B) |
| **Total Effort** | ~160 hours (across both engineers) |
| **Dev A Hours** | ~72 hours |
| **Dev B Hours** | ~88 hours |
| **R&D Hours** | ~35.5 hours (22% of total) |
| **Optional Experiment Hours** | ~16.5 hours (10% of total) |
| **Core Feature Hours** | ~108 hours (68% of total) |
| **API Endpoints** | 20 |
| **Database Tables** | 5 (Users, Projects, CollectedData, ChatSessions, ChatMessages) |
| **Data Source Integrations** | 3 primary + 4 optional tested |
| **LLM Providers Tested** | 4 (OpenAI, Gemini, Groq, Ollama) |
| **Experiments Conducted** | 12 (7 data pipeline + 5 AI/LLM) |

---

> **Document Created:** March 6, 2026  
> **Last Updated:** March 6, 2026  
> **Project Start:** March 7, 2026 (Saturday)  
> **Project End:** March 18, 2026 (Wednesday)  
> **Buffer Day:** March 19, 2026 (Thursday)  
> **Prepared for:** TalkWatch MVP — Social Media Data Pipeline
