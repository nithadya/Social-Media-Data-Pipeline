# TalkWatch MVP — Backend Task Plan (12 Days)

> **Total Client Timeline:** 13 days  
> **Development Days:** 12 days (1 day buffer kept for client review / unexpected issues)  
> **Team Size:** 1 Backend Developer  
> **Stack:** Python, FastAPI, SQLAlchemy, SQLite, Apify, DuckDuckGo, Trafilatura, LLM (OpenAI/Gemini)  
> **Scope:** Backend API only (no frontend, no deployment)  
> **Start Date:** ___________  
> **End Date:** ___________

---

## Summary Overview

| Phase | Days | Focus |
|-------|------|-------|
| Phase 1 | Day 1–2 | Project Setup, Auth & User Management |
| Phase 2 | Day 3–4 | Project CRUD & Data Models |
| Phase 3 | Day 5–7 | Data Collectors (Twitter, Instagram, Web) |
| Phase 4 | Day 8 | Data Pipeline & Orchestrator |
| Phase 5 | Day 9–10 | R&D + LLM Chatbot Implementation |
| Phase 6 | Day 11 | Data Export, Filtering & Pagination |
| Phase 7 | Day 12 | Testing, Bug Fixes & Documentation |

---

## Day-by-Day Task Breakdown

---

### DAY 1 — Project Setup & Authentication (Part 1)

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 1.1 | Project folder structure | Create `backend/app/` directory structure: `models/`, `schemas/`, `routers/`, `services/`, `utils/` | 0.5h | 🔴 Critical |
| 1.2 | Virtual environment setup | Create Python venv, install base dependencies (FastAPI, uvicorn, SQLAlchemy, etc.) | 0.5h | 🔴 Critical |
| 1.3 | Configuration module | `config.py` — Pydantic Settings, load from `.env` file (DB URL, JWT secret, API keys) | 1h | 🔴 Critical |
| 1.4 | Database setup | `database.py` — Async SQLAlchemy engine, session factory, `init_db()` for table creation | 1h | 🔴 Critical |
| 1.5 | User model | `models/user.py` — User table (id, email, username, hashed_password, is_active, created_at) | 1h | 🔴 Critical |
| 1.6 | User schemas | `schemas/user.py` — UserCreate, UserLogin, UserResponse, TokenResponse (Pydantic v2) | 1h | 🔴 Critical |
| 1.7 | Security utilities | `utils/security.py` — password hashing (bcrypt), JWT token create/verify, `get_current_user` dependency | 1.5h | 🔴 Critical |
| 1.8 | FastAPI app entry point | `main.py` — App instance, CORS middleware, lifespan (DB init), router includes | 0.5h | 🔴 Critical |

**Day 1 Total: ~7 hours**  
**Day 1 Deliverable:** Project structure ready, database initializes, security utils working

---

### DAY 2 — Authentication Endpoints & Testing

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 2.1 | Signup endpoint | `POST /api/auth/signup` — validate input, check duplicate email/username, hash password, create user, return token | 1.5h | 🔴 Critical |
| 2.2 | Login endpoint | `POST /api/auth/login` — verify email + password, return JWT access token | 1h | 🔴 Critical |
| 2.3 | Get current user endpoint | `GET /api/auth/me` — return authenticated user profile (requires Bearer token) | 0.5h | 🔴 Critical |
| 2.4 | Auth middleware testing | Test all auth flows manually: signup → login → access protected route → invalid token → expired token | 1h | 🔴 Critical |
| 2.5 | Error handling setup | Global exception handlers: 401 Unauthorized, 404 Not Found, 422 Validation Error, 500 Internal Error | 1h | 🟡 Important |
| 2.6 | `.env.example` file | Document all required environment variables with descriptions | 0.5h | 🟡 Important |
| 2.7 | `requirements.txt` | Finalize and lock all Python dependencies with versions | 0.5h | 🟡 Important |
| 2.8 | README.md | Basic setup instructions (how to install, configure, run the server) | 1h | 🟢 Nice |

**Day 2 Total: ~7 hours**  
**Day 2 Deliverable:** Full auth system working (signup, login, JWT protection)

---

### DAY 3 — Project Model & CRUD (Part 1)

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 3.1 | Project model | `models/project.py` — Project table (id, user_id FK, name, description, keywords JSON, start_date, end_date, platforms JSON, status enum, timestamps) | 1.5h | 🔴 Critical |
| 3.2 | Project schemas | `schemas/project.py` — ProjectCreate, ProjectUpdate, ProjectResponse, ProjectListResponse. Validate: allowed platforms = `["twitter", "instagram", "web"]`, keywords non-empty, date range valid | 1.5h | 🔴 Critical |
| 3.3 | Create project endpoint | `POST /api/projects` — authenticated, validate input, save to DB, return project | 1h | 🔴 Critical |
| 3.4 | List projects endpoint | `GET /api/projects` — list all projects for current user (paginated) | 1h | 🔴 Critical |
| 3.5 | Get single project | `GET /api/projects/{id}` — return project details + collection status + data counts | 1h | 🔴 Critical |
| 3.6 | Update project endpoint | `PUT /api/projects/{id}` — update name, description (only owner can update) | 1h | 🟡 Important |
| 3.7 | Delete project endpoint | `DELETE /api/projects/{id}` — soft delete or hard delete with all collected data | 1h | 🟡 Important |

**Day 3 Total: ~8 hours**  
**Day 3 Deliverable:** Full project CRUD working, validated input, owner-based access control

---

### DAY 4 — Collected Data Model & Data Endpoints

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 4.1 | CollectedData model | `models/collected_data.py` — Unified data table (id, project_id FK, platform, platform_post_id, text, url, media_urls JSON, author_username, author_display_name, author_followers, likes, comments, shares, views, hashtags JSON, mentions JSON, language, matched_keyword, published_at, collected_at) | 1.5h | 🔴 Critical |
| 4.2 | CollectedData schemas | `schemas/collected_data.py` — DataResponse, DataListResponse, DataFilterParams (platform, keyword, date range, sort, pagination) | 1h | 🔴 Critical |
| 4.3 | Get collected data endpoint | `GET /api/projects/{id}/data` — paginated list of collected data with filtering (by platform, keyword, date range) and sorting (by date, likes, comments) | 2h | 🔴 Critical |
| 4.4 | Data statistics endpoint | `GET /api/projects/{id}/stats` — return: total items, items per platform, items per keyword, date distribution, top authors, engagement totals | 2h | 🟡 Important |
| 4.5 | Collection status endpoint | `GET /api/projects/{id}/status` — return collection progress (pending/collecting/completed/failed, counts per platform) | 1h | 🟡 Important |
| 4.6 | Re-collect endpoint | `POST /api/projects/{id}/recollect` — trigger data collection again (e.g., updated keywords or date range) | 0.5h | 🟡 Important |

**Day 4 Total: ~8 hours**  
**Day 4 Deliverable:** Data model ready, data retrieval with filters/pagination, stats endpoint

---

### DAY 5 — Twitter/X Data Collector

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 5.1 | R&D: Apify Twitter actor | Test Apify Twitter Scraper actor manually via Apify Console: input formats, output fields, edge cases, error responses | 1h | 🔴 Critical |
| 5.2 | Twitter collector service | `services/twitter_collector.py` — `TwitterCollector` class with `collect()` method. Uses `apify-client` to call `apify/twitter-scraper` actor | 2h | 🔴 Critical |
| 5.3 | Keyword → search terms mapping | Convert user keywords to Twitter search format (handle phrases, hashtags, combine with OR) | 0.5h | 🔴 Critical |
| 5.4 | Data normalization | Map Apify output fields (id, text, likeCount, retweetCount, author.userName, etc.) to our unified `CollectedData` schema | 1.5h | 🔴 Critical |
| 5.5 | Date filtering | Filter results: only keep tweets where `createdAt` falls within user's project timeframe (start_date → end_date) | 0.5h | 🔴 Critical |
| 5.6 | Deduplication | Check `platform_post_id` (tweet ID) doesn't already exist in DB for this project before inserting | 0.5h | 🟡 Important |
| 5.7 | Error handling & retry | Handle: Apify API errors, timeout, empty results, actor run failures. Add retry logic (3 attempts with backoff) | 1h | 🟡 Important |
| 5.8 | Testing with real data | Run collector with 2-3 test keywords, verify data stored correctly in DB, check all fields populated | 1h | 🔴 Critical |

**Day 5 Total: ~8 hours**  
**Day 5 Deliverable:** Twitter collector working end-to-end with real Apify data

---

### DAY 6 — Instagram Data Collector

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 6.1 | R&D: Apify Instagram actor | Test Apify Instagram Hashtag Scraper via Console: input format, output fields, hashtag conversion, limitations | 1h | 🔴 Critical |
| 6.2 | Instagram collector service | `services/instagram_collector.py` — `InstagramCollector` class using `apify/instagram-hashtag-scraper` actor | 2h | 🔴 Critical |
| 6.3 | Keyword → hashtag conversion | Convert user keywords to Instagram hashtag format: `"artificial intelligence"` → `"artificialintelligence"`, `"#AI"` → `"AI"` (strip #), handle special chars | 1h | 🔴 Critical |
| 6.4 | Data normalization | Map Apify IG fields (caption, likesCount, commentsCount, ownerUsername, timestamp, etc.) to unified schema | 1.5h | 🔴 Critical |
| 6.5 | Date filtering | Convert Unix `timestamp` → datetime, filter by project timeframe | 0.5h | 🔴 Critical |
| 6.6 | Deduplication | Check IG post ID / shortCode doesn't already exist in DB for this project | 0.5h | 🟡 Important |
| 6.7 | Error handling | Handle: actor failures, empty results, Instagram-specific edge cases (private posts, deleted posts) | 0.5h | 🟡 Important |
| 6.8 | Testing with real data | Run collector with 2-3 hashtags, verify data stored correctly, all fields populated | 1h | 🔴 Critical |

**Day 6 Total: ~8 hours**  
**Day 6 Deliverable:** Instagram collector working end-to-end with real Apify data

---

### DAY 7 — Web Browsing Data Collector

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 7.1 | R&D: DuckDuckGo library | Test `duckduckgo-search` library: `ddgs.text()` for web results, `ddgs.news()` for news, timelimit param, result format, rate limits | 1h | 🔴 Critical |
| 7.2 | R&D: Trafilatura extraction | Test `trafilatura` with various URL types: news articles, blogs, forums. Check quality of extracted text, metadata (title, author, date) | 1h | 🔴 Critical |
| 7.3 | DuckDuckGo searcher | `WebBrowsingCollector` — `DuckDuckGoSearcher` class: search by keyword with time filter, return list of URLs + snippets (both web and news results) | 1.5h | 🔴 Critical |
| 7.4 | Google CSE searcher (optional) | `GoogleSearcher` class: call Google Custom Search API with `dateRestrict` param. Only activates if `GOOGLE_API_KEY` and `GOOGLE_CSE_ID` are configured | 1h | 🟡 Important |
| 7.5 | NewsAPI searcher (optional) | `NewsAPISearcher` class: call NewsAPI `/v2/everything` with `from`/`to` date params. Only activates if `NEWS_API_KEY` is configured | 1h | 🟡 Important |
| 7.6 | Content extraction | `ContentExtractor` class using Trafilatura: download URL → extract main text + metadata (title, author, date, language). Timeout handling, batch processing with delays | 1.5h | 🔴 Critical |
| 7.7 | URL deduplication & filtering | Normalize URLs (lowercase, strip tracking params), remove duplicate URLs across all search engines, filter out social media URLs (twitter.com, instagram.com) | 0.5h | 🟡 Important |
| 7.8 | Data normalization & storage | Map extracted web content to unified schema (platform="web", platform_post_id=URL, text=article text, author_username=domain, etc.) | 0.5h | 🔴 Critical |
| 7.9 | Testing with real data | Run full web collection pipeline with 2-3 keywords, check: search results found, content extracted, data stored correctly | 1h | 🔴 Critical |

**Day 7 Total: ~9 hours**  
**Day 7 Deliverable:** Web browsing collector working end-to-end (DDG + Trafilatura + optional Google/NewsAPI)

---

### DAY 8 — Data Pipeline Orchestrator & Background Tasks

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 8.1 | Data collector orchestrator | `services/data_collector.py` — Main `collect_data_for_project()` function: loads project, determines platforms, calls correct collectors, updates status | 2h | 🔴 Critical |
| 8.2 | Background task integration | Wire orchestrator to FastAPI `BackgroundTasks`: when project is created → trigger collection automatically. Handle: already collecting, re-collect requests | 1h | 🔴 Critical |
| 8.3 | Collection status tracking | Update project status throughout pipeline: `pending` → `collecting` → `completed` / `failed`. Store per-platform results count, errors | 1h | 🔴 Critical |
| 8.4 | Error isolation | If one platform collector fails, others should still complete. Store partial results + error messages per platform | 1h | 🟡 Important |
| 8.5 | Collection logging | Add structured logging throughout the pipeline: start/end times, items collected per platform, errors encountered, total duration | 1h | 🟡 Important |
| 8.6 | Apify credit monitoring | Track Apify API usage: log estimated credits consumed per run, warn if approaching free tier limit | 0.5h | 🟢 Nice |
| 8.7 | End-to-end pipeline test | Create a project with all 3 platforms + 2 keywords → verify all collectors run → check data in DB → verify status updates → check stats endpoint | 1.5h | 🔴 Critical |

**Day 8 Total: ~8 hours**  
**Day 8 Deliverable:** Full data pipeline working — create project → auto-collect from all platforms → data stored → status tracked

---

### DAY 9 — R&D: LLM Chatbot Architecture & Setup

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 9.1 | R&D: LLM provider options | Research and compare options for the chatbot LLM backend: | 2h | 🔴 Critical |
| | | **Option A:** OpenAI GPT-4o-mini API ($0.15/1M input tokens) — best quality, easiest setup | | |
| | | **Option B:** Google Gemini 2.0 Flash (free tier: 15 RPM) — free for MVP testing | | |
| | | **Option C:** Groq (Llama 3.x, free tier: 30 RPM) — free, fast, good quality | | |
| | | **Option D:** Ollama (local Llama/Mistral) — $0, runs on dev machine, no API key | | |
| | | **Option E:** HuggingFace Inference API (free tier) — various models | | |
| | | **Decision: Choose provider based on cost, quality, latency** | | |
| 9.2 | R&D: RAG vs context stuffing | Research approach to make LLM answer from our DB data: | 1.5h | 🔴 Critical |
| | | **Approach A (Simple — Context Stuffing):** Query DB for relevant data → stuff into LLM system prompt → LLM answers based on provided context. Best for MVP (simple, fast). | | |
| | | **Approach B (RAG with Embeddings):** Embed collected data into vector store → retrieve relevant chunks → send to LLM. Better for large datasets but complex setup. | | |
| | | **Approach C (SQL Agent):** LLM generates SQL queries to answer user questions. Most flexible but requires careful prompt engineering. | | |
| | | **Decision: Start with Approach A (context stuffing) for MVP, plan for Approach B later** | | |
| 9.3 | LLM service setup | `services/llm_service.py` — LLM client wrapper: configure chosen provider, API key, model name, temperature, max tokens. Support both OpenAI and Gemini interfaces | 1.5h | 🔴 Critical |
| 9.4 | Chat model & schema | `models/chat.py` — ChatSession table (id, project_id, user_id, created_at). ChatMessage table (id, session_id, role, content, created_at) | 1h | 🔴 Critical |
| 9.5 | Chat schemas | `schemas/chat.py` — ChatRequest (message, session_id?), ChatResponse (reply, session_id), ChatHistoryResponse | 0.5h | 🔴 Critical |
| 9.6 | System prompt design | Design the system prompt template: instruct LLM to answer ONLY from provided data, handle "I don't know", include data summary context, define response format | 1.5h | 🔴 Critical |

**Day 9 Total: ~8 hours**  
**Day 9 Deliverable:** LLM provider selected, architecture decided, models/schemas ready, system prompt designed, basic LLM call working

---

### DAY 10 — LLM Chatbot Implementation

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 10.1 | Context builder | `services/chat_context.py` — Query DB to build LLM context for a project: fetch recent/relevant collected data, summarize stats (total items, platforms, top authors, sentiment keywords), format as structured text for LLM prompt | 2h | 🔴 Critical |
| 10.2 | Keyword-based retrieval | When user asks a chat question, extract key terms → query `collected_data` table (SQL LIKE / full-text match) → include only matching rows in LLM context (limits token usage) | 1.5h | 🔴 Critical |
| 10.3 | Chat endpoint | `POST /api/projects/{id}/chat` — receive user message, build context from DB, send to LLM, return response. Include: session management, chat history (last N messages sent as context) | 2h | 🔴 Critical |
| 10.4 | Chat history endpoints | `GET /api/projects/{id}/chat/history` — list all chat sessions. `GET /api/projects/{id}/chat/{session_id}` — get messages for a session | 1h | 🟡 Important |
| 10.5 | Token management | Count tokens before sending to LLM (use `tiktoken` for OpenAI). If context too large: truncate oldest data, prioritize data matching user's question, summarize instead of raw data | 1h | 🟡 Important |
| 10.6 | Streaming response (optional) | If LLM provider supports streaming (OpenAI/Gemini do), implement SSE (Server-Sent Events) endpoint for real-time token-by-token response | 1h | 🟢 Nice |
| 10.7 | Testing chatbot | Test with real project data: ask factual questions ("What are people saying about X?"), verify answers use DB data, test edge cases (empty project, no data, unrelated questions) | 1.5h | 🔴 Critical |

**Day 10 Total: ~10 hours**  
**Day 10 Deliverable:** Working chatbot — user asks questions about their project data, LLM answers based on collected DB data, chat history saved

---

### DAY 11 — Data Export, Advanced Filtering & Polish

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 11.1 | CSV export endpoint | `GET /api/projects/{id}/export/csv` — export all collected data as a downloadable CSV file (with filters applied if query params provided) | 1.5h | 🟡 Important |
| 11.2 | JSON export endpoint | `GET /api/projects/{id}/export/json` — export as JSON file download | 0.5h | 🟡 Important |
| 11.3 | Advanced filtering | Enhance data retrieval filters: by platform, keyword, date range, min likes, min comments, language, author, text search (LIKE query) | 1.5h | 🟡 Important |
| 11.4 | Sorting options | Sort collected data by: date (newest/oldest), likes (highest), comments (highest), shares (highest), relevance | 0.5h | 🟡 Important |
| 11.5 | Data summary statistics | Enhance `/stats` endpoint: total per platform, per keyword, engagement averages, top 10 posts by likes, top 5 authors by follower count, daily distribution chart data | 1.5h | 🟡 Important |
| 11.6 | API rate limiting | Add basic rate limiting to API endpoints (slowapi or custom middleware): prevent abuse, 100 req/min per user | 1h | 🟡 Important |
| 11.7 | Input sanitization | Review all endpoints for SQL injection safety (parameterized queries via SQLAlchemy), XSS in text fields, path traversal in export | 1h | 🟡 Important |
| 11.8 | Config validation | Validate all config on startup: check required API keys present, DB connectable, warn if optional keys missing | 0.5h | 🟢 Nice |

**Day 11 Total: ~8 hours**  
**Day 11 Deliverable:** Export functionality, polished filtering/sorting, security hardened, rate limited

---

### DAY 12 — Testing, Bug Fixes & Documentation

| # | Task | Description | Est. Hours | Priority |
|---|------|-------------|-----------|----------|
| 12.1 | Integration testing | Test complete flow end-to-end: signup → login → create project → wait for collection → view data → filter data → export → chat with LLM → check history | 2h | 🔴 Critical |
| 12.2 | Edge case testing | Test: empty keywords, very long keywords, special characters in keywords, overlapping projects, concurrent collection, expired JWT, invalid project IDs, empty chat | 1.5h | 🔴 Critical |
| 12.3 | Error scenario testing | Test: Apify down/timeout, DuckDuckGo blocked, LLM API error, DB connection lost, invalid API keys, rate limit exceeded | 1h | 🟡 Important |
| 12.4 | Bug fixes | Fix all bugs discovered during testing (buffer: 2 hours expected) | 2h | 🔴 Critical |
| 12.5 | API documentation | Review auto-generated Swagger/OpenAPI docs (`/docs`): add endpoint descriptions, request/response examples, error codes for each endpoint | 1h | 🟡 Important |
| 12.6 | Final README update | Complete setup guide: prerequisites, installation steps, .env configuration, how to run, API overview, example API calls (curl/httpie), known limitations | 1h | 🟡 Important |
| 12.7 | Code cleanup | Remove debug prints, unused imports, TODO comments. Add docstrings to all service classes and main functions. Ensure consistent code style | 0.5h | 🟢 Nice |
| 12.8 | Final handover checklist | Verify: all endpoints working, all .env vars documented, requirements.txt complete, README accurate, Swagger docs accessible, no hardcoded secrets | 0.5h | 🔴 Critical |

**Day 12 Total: ~9.5 hours**  
**Day 12 Deliverable:** Fully tested, documented, and handover-ready backend

---

## R&D Time Summary

| Day | R&D Task | Hours | Purpose |
|-----|----------|-------|---------|
| Day 5 | Apify Twitter actor testing | 1h | Understand actor inputs/outputs, edge cases |
| Day 6 | Apify Instagram actor testing | 1h | Understand actor inputs/outputs, hashtag format |
| Day 7 | DuckDuckGo library testing | 1h | Understand search API, time filters, rate limits |
| Day 7 | Trafilatura extraction testing | 1h | Understand content extraction quality, failure cases |
| Day 9 | LLM provider comparison | 2h | Choose between OpenAI/Gemini/Groq/Ollama |
| Day 9 | RAG vs Context Stuffing research | 1.5h | Choose data-to-LLM architecture |
| Day 9 | System prompt engineering | 1.5h | Design effective prompt for DB-grounded answers |
| **TOTAL** | | **9 hours** | |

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
| GET | `/api/projects/{id}/chat/history` | List chat sessions | ✅ Required |
| GET | `/api/projects/{id}/chat/{session_id}` | Get chat session messages | ✅ Required |

**Total Endpoints: 16**

---

## LLM Chatbot — Technical Details

### Architecture: Context Stuffing (MVP Approach)

```
User asks: "What are people saying about Tesla on Twitter?"
                │
                ▼
┌─────────────────────────────────────────────────────────┐
│  STEP 1: EXTRACT KEY TERMS                              │
│                                                          │
│  User question → extract: "Tesla", "Twitter"            │
│  → Use these to query our database                      │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  STEP 2: QUERY DATABASE                                 │
│                                                          │
│  SELECT * FROM collected_data                           │
│  WHERE project_id = ? AND platform = 'twitter'          │
│  AND (text LIKE '%Tesla%'                               │
│       OR matched_keyword LIKE '%Tesla%')                │
│  ORDER BY published_at DESC                             │
│  LIMIT 50                                               │
│                                                          │
│  Also get stats:                                        │
│  - Total Tesla tweets: 127                              │
│  - Average likes: 45                                    │
│  - Top authors: @elonmusk, @tesla, @electrifyNews       │
│  - Date range: Mar 1–6, 2026                            │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  STEP 3: BUILD LLM PROMPT                               │
│                                                          │
│  SYSTEM: You are TalkWatch AI assistant. Answer the     │
│  user's question ONLY based on the data provided below. │
│  If the data doesn't contain the answer, say so.        │
│  Always cite specific posts/sources.                    │
│                                                          │
│  PROJECT DATA SUMMARY:                                  │
│  - Project: "EV Brand Monitor"                          │
│  - Total collected items: 342                           │
│  - Twitter: 127, Instagram: 89, Web: 126               │
│  - Date range: 2026-03-01 to 2026-03-06                │
│                                                          │
│  RELEVANT DATA (50 most recent Twitter posts about      │
│  Tesla):                                                │
│  1. @elonmusk: "Tesla just hit 500K deliveries..."      │
│     Likes: 234K | Date: 2026-03-05                      │
│  2. @electrifyNews: "Tesla Model Y dominates..."        │
│     Likes: 1.2K | Date: 2026-03-04                     │
│  ... (up to 50 items)                                   │
│                                                          │
│  USER: What are people saying about Tesla on Twitter?   │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  STEP 4: LLM GENERATES RESPONSE                        │
│                                                          │
│  "Based on 127 Twitter posts collected between           │
│  March 1-6, 2026, here's what people are saying         │
│  about Tesla:                                           │
│                                                          │
│  📊 Key themes:                                          │
│  1. Tesla deliveries hit a record...                    │
│  2. Model Y pricing discussions...                      │
│  3. Charging network expansion...                       │
│                                                          │
│  The most engaged post was by @elonmusk with            │
│  234K likes, announcing..."                             │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│  STEP 5: SAVE & RETURN                                  │
│                                                          │
│  Save user message + LLM response to chat_messages      │
│  Return response to user via API                        │
└─────────────────────────────────────────────────────────┘
```

### LLM Provider Options (Detailed Comparison)

| Provider | Model | Cost (Input) | Cost (Output) | Free Tier | Quality | Latency | Setup |
|----------|-------|-------------|---------------|-----------|---------|---------|-------|
| **OpenAI** | GPT-4o-mini | $0.15/1M tokens | $0.60/1M tokens | ❌ Pay-per-use | ⭐⭐⭐⭐⭐ | ~1-3s | API key from https://platform.openai.com/ |
| **OpenAI** | GPT-4o | $2.50/1M tokens | $10.00/1M tokens | ❌ Pay-per-use | ⭐⭐⭐⭐⭐ | ~2-5s | Same |
| **Google** | Gemini 2.0 Flash | $0.10/1M tokens | $0.40/1M tokens | ✅ 15 RPM free | ⭐⭐⭐⭐ | ~1-2s | API key from https://aistudio.google.com/ |
| **Groq** | Llama 3.3 70B | $0.59/1M tokens | $0.79/1M tokens | ✅ 30 RPM free | ⭐⭐⭐⭐ | ~0.5-1s | API key from https://console.groq.com/ |
| **Groq** | Llama 3.1 8B | $0.05/1M tokens | $0.08/1M tokens | ✅ 30 RPM free | ⭐⭐⭐ | ~0.3s | Same |
| **Ollama** | Llama 3.x / Mistral | $0 (local) | $0 (local) | ✅ Unlimited | ⭐⭐⭐⭐ | ~3-10s | Install from https://ollama.ai/ |
| **HuggingFace** | Various open models | $0 (free tier) | $0 (free tier) | ✅ Rate limited | ⭐⭐⭐ | ~2-5s | Token from https://huggingface.co/ |

### Recommended LLM Strategy

```
FOR MVP TESTING (Day 9-10):
  → Use Gemini 2.0 Flash (free, good quality, easy setup)
  → Or Groq Llama 3.3 (free, fastest response)

FOR CLIENT DEMO:
  → Use OpenAI GPT-4o-mini ($0.15/1M tokens — very cheap, best quality)

FOR PRODUCTION:
  → OpenAI GPT-4o or GPT-4o-mini (most reliable)
  → With fallback to Gemini
```

### Example Chat Questions the Bot Can Answer

| Question Type | Example | How It's Answered |
|--------------|---------|-------------------|
| **Summary** | "What's the overall sentiment about our brand?" | Analyze text of all collected data, summarize themes |
| **Platform-specific** | "What are people saying on Instagram?" | Filter data where platform=instagram, summarize |
| **Keyword-specific** | "What's the buzz around our new product launch?" | Filter by matched_keyword, summarize |
| **Top content** | "What's the most liked post?" | Sort by likes DESC, return top result |
| **Author insights** | "Who are the top influencers talking about us?" | Group by author, sort by followers |
| **Trend analysis** | "How has sentiment changed over the week?" | Group by date, analyze text themes per day |
| **Comparison** | "Is Twitter or Instagram more active?" | Count items per platform, compare engagement |
| **Specific data** | "Show me negative posts about our service" | Search text for negative keywords, return matches |

---

## Database Models Summary

```
┌──────────────┐     ┌──────────────┐     ┌──────────────────┐
│    USERS     │     │   PROJECTS   │     │  COLLECTED_DATA  │
├──────────────┤     ├──────────────┤     ├──────────────────┤
│ id (UUID PK) │────<│ id (UUID PK) │────<│ id (UUID PK)     │
│ email        │     │ user_id (FK) │     │ project_id (FK)  │
│ username     │     │ name         │     │ platform         │
│ hashed_pass  │     │ description  │     │ platform_post_id │
│ is_active    │     │ keywords[]   │     │ text             │
│ created_at   │     │ start_date   │     │ url              │
└──────────────┘     │ end_date     │     │ media_urls[]     │
                     │ platforms[]  │     │ author_username  │
                     │ status       │     │ author_display   │
                     │ created_at   │     │ author_followers │
                     │ updated_at   │     │ likes            │
                     └──────────────┘     │ comments         │
                            │             │ shares           │
                     ┌──────────────┐     │ views            │
                     │ CHAT_SESSION │     │ hashtags[]       │
                     ├──────────────┤     │ mentions[]       │
                     │ id (UUID PK) │     │ language         │
                     │ project_id   │     │ matched_keyword  │
                     │ user_id      │     │ published_at     │
                     │ created_at   │     │ collected_at     │
                     └──────┬───────┘     └──────────────────┘
                            │
                     ┌──────────────┐
                     │ CHAT_MESSAGE │
                     ├──────────────┤
                     │ id (UUID PK) │
                     │ session_id   │
                     │ role         │  ← "user" | "assistant"
                     │ content      │
                     │ created_at   │
                     └──────────────┘
```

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
openai==1.50.0            # For OpenAI GPT models
google-generativeai==0.8.0 # For Google Gemini models
# groq==0.11.0            # For Groq (Llama) — uncomment if using

# Token counting (for context management)
tiktoken==0.8.0

# Rate limiting
slowapi==0.1.9

# Export
python-csv==0.0.13
```

---

## Risk Buffer

| Scenario | Impact | Buffer Used |
|----------|--------|-------------|
| Apify actor behavior differs from docs | Medium | Day 5-6 R&D time covers this |
| LLM prompt needs multiple iterations | Medium | Day 9 has 1.5h dedicated to prompt engineering |
| DuckDuckGo rate limiting during testing | Low | Retry logic + delays handle this |
| Unforeseen bugs in data pipeline | Medium | Day 12 has 2h bug fix buffer |
| Client requests minor scope change | Low | Day 13 (buffer day) absorbs this |
| **Total buffer:** | | **Day 13 (1 full day) + 2h on Day 12** |

---

## Daily Progress Checkpoints

| Day | Checkpoint | How to Verify |
|-----|-----------|---------------|
| Day 1 | Server starts, DB tables created | `uvicorn app.main:app` runs without errors |
| Day 2 | Auth works end-to-end | Signup → Login → Access `/me` with token |
| Day 3 | Projects CRUD works | Create, list, get, update, delete projects via API |
| Day 4 | Data model ready, endpoints respond | GET `/projects/{id}/data` returns empty list (no collection yet) |
| Day 5 | Twitter collector returns real data | Run collector with test keyword, see tweets in DB |
| Day 6 | Instagram collector returns real data | Run collector with test hashtag, see posts in DB |
| Day 7 | Web collector returns real data | Run collector with test keyword, see articles in DB |
| Day 8 | Full pipeline works | Create project → all 3 platforms collect → status = completed |
| Day 9 | LLM call works, chat models ready | Send test message to LLM → get response |
| Day 10 | Chatbot answers from DB data | Ask about collected project data → get grounded answer |
| Day 11 | Export works, filters work | Download CSV/JSON, test all filter combinations |
| Day 12 | All tests pass, docs complete | Full flow test passes, README accurate, Swagger docs clean |

---

> **Document Created:** March 6, 2026  
> **Prepared for:** TalkWatch MVP Project  
> **Estimated Total Effort:** ~91 hours across 12 days  
> **R&D Time Included:** ~9 hours (Days 5, 6, 7, 9)
