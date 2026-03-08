# TalkWatch MVP — Full Project Configuration Document

> **Version:** 1.0.0
> **Last Updated:** March 8, 2026
> **Project Type:** Social Media Monitoring & Analytics Platform
> **GitHub:** `nithadya/Social-Media-Data-Pipeline`

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Architecture Overview](#2-architecture-overview)
3. [Technology Stack](#3-technology-stack)
4. [Folder Structure](#4-folder-structure)
5. [Environment Configuration](#5-environment-configuration)
6. [Database Configuration](#6-database-configuration)
7. [Database Schema (ERD)](#7-database-schema-erd)
8. [Authentication System](#8-authentication-system)
9. [API Endpoints Reference](#9-api-endpoints-reference)
10. [Data Collection Pipeline](#10-data-collection-pipeline)
11. [LLM Chat System](#11-llm-chat-system)
12. [Stats & Visualization Data](#12-stats--visualization-data)
13. [Ngrok Configuration](#13-ngrok-configuration)
14. [Dependency Reference](#14-dependency-reference)
15. [Setup & Run Instructions](#15-setup--run-instructions)

---

## 1. Project Overview

**TalkWatch** is a social media monitoring and analytics MVP that collects data from three platforms — **Twitter/X**, **Instagram**, and **Google Web Search** — using a single Apify free-tier account. Users create projects with keywords, select platforms and timeframes, and the system automatically collects, stores, and analyzes social media data. An integrated LLM chatbot (Gemini or Groq) answers questions about the collected data.

### Core Capabilities

| Feature                            | Description                                                              |
| ---------------------------------- | ------------------------------------------------------------------------ |
| **Multi-platform data collection** | Scrape Twitter, Instagram, and Google via Apify actors                   |
| **Keyword-based monitoring**       | Multiple keywords per project — data collected for ALL keywords          |
| **Flexible timeframes**            | Preset (24h, 7d, 30d, 90d) or custom date range                          |
| **Background processing**          | Data collection runs in background via FastAPI BackgroundTasks           |
| **Chart-ready statistics**         | Stats endpoint returns pre-aggregated data for frontend charts           |
| **AI-powered chat**                | LLM chatbot with project data as context (Gemini primary, Groq fallback) |
| **User isolation**                 | Each user only sees their own projects and data                          |
| **Ngrok tunneling**                | Expose local backend for frontend developer access                       |

---

## 2. Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        CLIENT (Frontend)                         │
│                  (connects via localhost or ngrok)                │
└──────────────────────────────┬──────────────────────────────────┘
                               │ HTTP/JSON
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                      FastAPI Application                         │
│                                                                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐        │
│  │Auth Router│  │Projects  │  │Data Router│  │Chat Router│       │
│  │/api/auth  │  │Router    │  │/api/../   │  │/api/../   │       │
│  │           │  │/api/proj │  │data       │  │chat       │       │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘  └────┬─────┘        │
│       │              │              │              │              │
│  ┌────▼──────────────▼──────────────▼──────────────▼────┐       │
│  │                   Service Layer                       │       │
│  │  ┌────────────┐ ┌────────────┐ ┌────────────────┐    │       │
│  │  │ Collectors │ │Orchestrator│ │  LLM Service   │    │       │
│  │  │ (Twitter,  │ │(Background │ │ (Gemini/Groq)  │    │       │
│  │  │ Instagram, │ │  Tasks)    │ │                │    │       │
│  │  │ Google)    │ │            │ │                │    │       │
│  │  └──────┬─────┘ └────┬──────┘ └───────┬────────┘    │       │
│  └─────────┼────────────┼────────────────┼──────────────┘       │
│            │            │                │                       │
└────────────┼────────────┼────────────────┼───────────────────────┘
             │            │                │
    ┌────────▼──┐   ┌─────▼─────┐   ┌──────▼──────┐
    │  Apify    │   │PostgreSQL │   │ Gemini API  │
    │  Cloud    │   │  (Docker) │   │ / Groq API  │
    │  Actors   │   │           │   │             │
    └───────────┘   └───────────┘   └─────────────┘
```

### Request Flow

1. **User signs up/logs in** → receives JWT token
2. **User creates project** → project saved to DB + background collection triggered
3. **Background collector** → resolves timeframe → calls Apify actors per platform/keyword → saves results to DB → updates project status
4. **User queries data** → paginated list or aggregated stats (for charts)
5. **User chats with LLM** → project data loaded as context → LLM generates response

### Application Startup Flowchart

```mermaid
flowchart TD
    A["python run.py"] --> B{USE_NGROK = true?}
    B -- Yes --> C[Set ngrok auth token]
    C --> D[Create ngrok tunnel on port 8000]
    D --> E[Print public ngrok URL]
    E --> F[Start Uvicorn server on 0.0.0.0:8000]
    B -- No --> F
    F --> G[FastAPI lifespan event triggers]
    G --> H["init_db() — create async engine"]
    H --> I["Run Base.metadata.create_all()"]
    I --> J[All tables created if not exist]
    J --> K[Application ready — accepting requests]
    K --> L{Request arrives}
    L --> M[CORS middleware processes headers]
    M --> N[Route matched to correct Router]
    N --> O[Handler processes request]
    O --> P[JSON response returned to client]
```

### Full User Journey Flowchart

```mermaid
flowchart TD
    A[User opens app] --> B[POST /api/auth/signup or /login]
    B --> C[Receive JWT token]
    C --> D[POST /api/projects/ — create project]
    D --> E[Project saved to DB with status=pending]
    E --> F[Background task triggered automatically]
    F --> G[Collector resolves timeframe dates]
    G --> H[Loop through each platform + keyword]
    H --> I[Call Apify actors via API]
    I --> J[Save results to collected_data table]
    J --> K{More platforms/keywords?}
    K -- Yes --> H
    K -- No --> L[Project status = completed]
    L --> M[GET /data/ — view paginated results]
    L --> N[GET /data/stats — view chart-ready stats]
    L --> O[POST /chat/ — ask LLM about the data]
    O --> P[LLM reads project data as context]
    P --> Q[LLM generates analysis response]
```

---

## 3. Technology Stack

### Backend Framework

| Component     | Technology | Version | Purpose                                       |
| ------------- | ---------- | ------- | --------------------------------------------- |
| Web Framework | FastAPI    | 0.115.0 | Async Python API framework                    |
| ASGI Server   | Uvicorn    | 0.30.0  | High-performance async server                 |
| Python        | Python     | 3.11+   | Runtime (requires `str \| None` union syntax) |

### Database

| Component | Technology     | Version     | Purpose                            |
| --------- | -------------- | ----------- | ---------------------------------- |
| Database  | PostgreSQL     | 16 (Alpine) | Primary data store                 |
| ORM       | SQLAlchemy     | 2.0.35      | Async ORM with mapped_column style |
| Driver    | asyncpg        | 0.30.0      | Async PostgreSQL driver            |
| Container | Docker Compose | 3.8         | PostgreSQL containerization        |

### Authentication

| Component    | Technology       | Version | Purpose                       |
| ------------ | ---------------- | ------- | ----------------------------- |
| JWT          | python-jose      | 3.3.0   | Token creation & verification |
| Hashing      | passlib (bcrypt) | 1.7.4   | Password hashing              |
| Form parsing | python-multipart | 0.0.12  | OAuth2 form data parsing      |

### Data Collection

| Component   | Technology      | Version | Purpose                                     |
| ----------- | --------------- | ------- | ------------------------------------------- |
| API Client  | apify-client    | 1.8.0   | Call Apify cloud actors                     |
| HTTP Client | httpx           | 0.27.0  | Async HTTP requests                         |
| Account     | Apify Free Tier | —       | $5/month shared credits for all 3 platforms |

### Apify Actors Used

| Platform  | Actor ID                          | Data Source                      |
| --------- | --------------------------------- | -------------------------------- |
| Twitter/X | `apify/twitter-scraper`           | Tweet search with date operators |
| Instagram | `apify/instagram-hashtag-scraper` | Hashtag-based post scraping      |
| Google    | `apify/google-search-scraper`     | Web search results               |

### LLM Integration

| Component    | Technology              | Version                   | Purpose          |
| ------------ | ----------------------- | ------------------------- | ---------------- |
| Primary LLM  | Google Gemini 2.0 Flash | google-generativeai 0.8.0 | Free chat AI     |
| Fallback LLM | Groq (Llama 3.3 70B)    | groq 0.11.0               | Free fallback AI |

### Configuration & Utilities

| Component | Technology        | Version | Purpose                       |
| --------- | ----------------- | ------- | ----------------------------- |
| Settings  | pydantic-settings | 2.5.0   | Type-safe .env loading        |
| Tunneling | pyngrok           | 7.2.0   | Expose local server via ngrok |

---

## 4. Folder Structure

```
TALKWATCH-MVP/
├── .gitignore
├── docs/
│   ├── BACKEND_TASK_PLAN_12_DAYS.md
│   ├── DATA_ACQUISITION_GUIDE.md
│   ├── DATA_GATHERING_PLAN.md
│   └── PROJECT_CONFIGURATION.md        ← this file
│
└── backend/
    ├── docker-compose.yml               # PostgreSQL 16 container
    ├── requirements.txt                 # Python dependencies (13 packages)
    ├── .env.example                     # Environment variable template
    ├── .env                             # (gitignored) actual secrets
    ├── run.py                           # Entry point: uvicorn + optional ngrok
    ├── README.md                        # Quick-start guide
    │
    └── app/
        ├── __init__.py
        ├── config.py                    # Settings class (loads .env)
        ├── database.py                  # Async engine, session factory, init_db()
        ├── main.py                      # FastAPI app, CORS, lifespan, routers
        │
        ├── models/                      # SQLAlchemy ORM models
        │   ├── __init__.py
        │   ├── user.py                  # User table
        │   ├── project.py               # Project table
        │   ├── collected_data.py        # CollectedData table
        │   └── chat.py                  # ChatSession + ChatMessage tables
        │
        ├── schemas/                     # Pydantic v2 request/response schemas
        │   ├── __init__.py
        │   ├── user.py                  # UserCreate, UserLogin, TokenResponse
        │   ├── project.py               # ProjectCreate, ProjectResponse, TimeframeType
        │   ├── collected_data.py        # DataListResponse, StatsResponse
        │   └── chat.py                  # ChatSendMessage, ChatResponse
        │
        ├── routers/                     # API route handlers
        │   ├── __init__.py
        │   ├── auth.py                  # POST signup, login; GET me
        │   ├── projects.py              # CRUD + collect trigger
        │   ├── data.py                  # GET data (paginated) + stats (charts)
        │   └── chat.py                  # POST message, GET sessions/history
        │
        ├── services/                    # Business logic layer
        │   ├── __init__.py
        │   ├── twitter_collector.py     # Apify twitter-scraper integration
        │   ├── instagram_collector.py   # Apify instagram-hashtag-scraper
        │   ├── google_collector.py      # Apify google-search-scraper
        │   ├── collector.py             # Orchestrator: resolves dates, loops platforms
        │   └── llm_service.py           # Context builder + Gemini/Groq caller
        │
        └── utils/
            ├── __init__.py
            └── security.py              # Password hashing, JWT, get_current_user
```

### File Count Summary

| Category       | Files                                          |
| -------------- | ---------------------------------------------- |
| Infrastructure | 3 (docker-compose, requirements, .env.example) |
| Entry points   | 2 (run.py, main.py)                            |
| Config/DB      | 2 (config.py, database.py)                     |
| Models         | 4 + **init**                                   |
| Schemas        | 4 + **init**                                   |
| Routers        | 4 + **init**                                   |
| Services       | 5 + **init**                                   |
| Utils          | 1 + **init**                                   |
| **Total**      | **~32 files**                                  |

---

## 5. Environment Configuration

### `.env.example` Template

```env
# ── Database (PostgreSQL on Docker) ──
DATABASE_URL=postgresql+asyncpg://talkwatch:talkwatch123@localhost:5432/talkwatch_db

# ── JWT Authentication ──
JWT_SECRET_KEY=your-super-secret-key-change-this
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=1440

# ── Apify (free tier — $5/month credits, single account for all 3 platforms) ──
APIFY_API_TOKEN=your-apify-api-token

# ── LLM Chat (choose one or both) ──
GEMINI_API_KEY=your-gemini-api-key
GROQ_API_KEY=your-groq-api-key

# ── Ngrok (optional — for exposing backend to frontend dev) ──
NGROK_AUTH_TOKEN=your-ngrok-auth-token
USE_NGROK=false
```

### Variable Reference

| Variable             | Required | Default                                                                   | Description                                                           |
| -------------------- | -------- | ------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| `DATABASE_URL`       | Yes      | `postgresql+asyncpg://talkwatch:talkwatch123@localhost:5432/talkwatch_db` | PostgreSQL async connection string                                    |
| `JWT_SECRET_KEY`     | Yes      | `change-this-secret-key`                                                  | Secret for signing JWT tokens — **must change in production**         |
| `JWT_ALGORITHM`      | No       | `HS256`                                                                   | JWT signing algorithm                                                 |
| `JWT_EXPIRE_MINUTES` | No       | `1440` (24 hours)                                                         | Token expiry duration in minutes                                      |
| `APIFY_API_TOKEN`    | Yes\*    | `""`                                                                      | Apify API token from console.apify.com — required for data collection |
| `GEMINI_API_KEY`     | Yes\*\*  | `""`                                                                      | Google Gemini API key — for LLM chat                                  |
| `GROQ_API_KEY`       | Yes\*\*  | `""`                                                                      | Groq API key — fallback LLM                                           |
| `NGROK_AUTH_TOKEN`   | No       | `""`                                                                      | Ngrok auth token for tunneling                                        |
| `USE_NGROK`          | No       | `false`                                                                   | Set `true` to enable ngrok tunnel on startup                          |

> \*Required for data collection to work.
> \*\*At least one LLM key required for chat to work.

### Settings Loader (`app/config.py`)

The `Settings` class uses `pydantic-settings` to automatically load values from `.env`:

```python
class Settings(BaseSettings):
    model_config = {"env_file": ".env", "extra": "ignore"}
```

- Values in `.env` override the defaults in the class
- Unknown variables in `.env` are silently ignored (`extra = "ignore"`)
- Accessed globally via `from app.config import settings`

---

## 6. Database Configuration

### Docker Compose (`docker-compose.yml`)

```yaml
services:
  db:
    image: postgres:16-alpine
    container_name: talkwatch_db
    restart: unless-stopped
    environment:
      POSTGRES_USER: talkwatch
      POSTGRES_PASSWORD: talkwatch123
      POSTGRES_DB: talkwatch_db
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
```

| Setting          | Value                              |
| ---------------- | ---------------------------------- |
| Image            | `postgres:16-alpine` (lightweight) |
| Container name   | `talkwatch_db`                     |
| User             | `talkwatch`                        |
| Password         | `talkwatch123`                     |
| Database         | `talkwatch_db`                     |
| Host port        | `5432`                             |
| Data persistence | Named volume `postgres_data`       |

### Connection String

```
postgresql+asyncpg://talkwatch:talkwatch123@localhost:5432/talkwatch_db
```

| Part     | Value                        |
| -------- | ---------------------------- |
| Driver   | `postgresql+asyncpg` (async) |
| User     | `talkwatch`                  |
| Password | `talkwatch123`               |
| Host     | `localhost`                  |
| Port     | `5432`                       |
| Database | `talkwatch_db`               |

### SQLAlchemy Configuration (`app/database.py`)

```python
engine = create_async_engine(settings.DATABASE_URL, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
```

- **`echo=False`** — no SQL logging (set to `True` for debugging)
- **`expire_on_commit=False`** — objects remain accessible after commit without re-query
- **Auto-create tables** — `init_db()` runs `Base.metadata.create_all` on startup via FastAPI lifespan

### Database Initialization Flowchart

```mermaid
flowchart TD
    A[FastAPI app starts — lifespan event] --> B["Call init_db()"]
    B --> C["Create async engine from DATABASE_URL"]
    C --> D{PostgreSQL container running?}
    D -- No --> E["Connection error — app fails to start"]
    D -- Yes --> F["engine.begin() — open connection"]
    F --> G["Run conn.run_sync(Base.metadata.create_all)"]
    G --> H{Tables already exist?}
    H -- Yes --> I[Skip — no changes made]
    H -- No --> J["Create tables: users, projects,\ncollected_data, chat_sessions, chat_messages"]
    I --> K[Database ready for queries]
    J --> K
    K --> L["AsyncSessionLocal available for dependency injection"]
```

### Database Request Lifecycle Flowchart

```mermaid
flowchart TD
    A[API request arrives] --> B["FastAPI calls get_db() dependency"]
    B --> C["AsyncSessionLocal() creates new session"]
    C --> D[Session yielded to route handler]
    D --> E[Handler performs DB operations]
    E --> F{Operations successful?}
    F -- Yes --> G["Session auto-commits (if needed)"]
    F -- No --> H["Session rolls back on exception"]
    G --> I[Session closed automatically]
    H --> I
    I --> J[Response returned to client]
```

---

## 7. Database Schema (ERD)

### Table: `users`

| Column            | Type           | Constraints             | Description            |
| ----------------- | -------------- | ----------------------- | ---------------------- |
| `id`              | `String(36)`   | PRIMARY KEY, UUID       | Auto-generated UUID    |
| `username`        | `String(50)`   | UNIQUE, NOT NULL, INDEX | Login identifier       |
| `hashed_password` | `String(255)`  | NOT NULL                | bcrypt hash            |
| `is_active`       | `Boolean`      | DEFAULT `true`          | Account status         |
| `created_at`      | `DateTime(tz)` | DEFAULT `now()`         | Registration timestamp |

### Table: `projects`

| Column           | Type           | Constraints              | Description                                                                 |
| ---------------- | -------------- | ------------------------ | --------------------------------------------------------------------------- |
| `id`             | `String(36)`   | PRIMARY KEY, UUID        | Auto-generated UUID                                                         |
| `user_id`        | `String(36)`   | FK → `users.id`, CASCADE | Project owner                                                               |
| `name`           | `String(200)`  | NOT NULL                 | Project name                                                                |
| `description`    | `Text`         | NULLABLE                 | Optional description                                                        |
| `keywords`       | `JSON`         | DEFAULT `[]`             | List of search keywords                                                     |
| `platforms`      | `JSON`         | DEFAULT `[]`             | List of platforms to scrape                                                 |
| `timeframe_type` | `String(20)`   | NOT NULL                 | `last_24_hours`, `last_7_days`, `last_30_days`, `last_90_days`, or `custom` |
| `start_date`     | `Date`         | NULLABLE                 | Custom range start (only for `custom`)                                      |
| `end_date`       | `Date`         | NULLABLE                 | Custom range end (only for `custom`)                                        |
| `status`         | `String(20)`   | DEFAULT `pending`        | `pending`, `collecting`, `completed`, `failed`                              |
| `created_at`     | `DateTime(tz)` | DEFAULT `now()`          | Creation timestamp                                                          |

### Table: `collected_data`

| Column             | Type           | Constraints                        | Description                                 |
| ------------------ | -------------- | ---------------------------------- | ------------------------------------------- |
| `id`               | `String(36)`   | PRIMARY KEY, UUID                  | Auto-generated UUID                         |
| `project_id`       | `String(36)`   | FK → `projects.id`, CASCADE, INDEX | Parent project                              |
| `platform`         | `String(20)`   | NOT NULL, INDEX                    | `twitter`, `instagram`, or `google`         |
| `platform_post_id` | `String(255)`  | NULLABLE                           | Original post ID from platform              |
| `content`          | `Text`         | NULLABLE                           | Post text / search description              |
| `url`              | `String(1000)` | NULLABLE                           | Link to original content                    |
| `media_urls`       | `JSON`         | DEFAULT `[]`                       | List of image/video URLs                    |
| `post_type`        | `String(50)`   | NULLABLE                           | `tweet`, `retweet`, `post`, `search_result` |
| `author_username`  | `String(255)`  | NULLABLE, INDEX                    | Author handle / domain                      |
| `author_name`      | `String(255)`  | NULLABLE                           | Display name / page title                   |
| `author_avatar`    | `String(1000)` | NULLABLE                           | Profile picture URL                         |
| `likes`            | `Integer`      | DEFAULT `0`                        | Like count                                  |
| `comments`         | `Integer`      | DEFAULT `0`                        | Comment/reply count                         |
| `shares`           | `Integer`      | DEFAULT `0`                        | Retweet/share count                         |
| `views`            | `Integer`      | DEFAULT `0`                        | View count                                  |
| `hashtags`         | `JSON`         | DEFAULT `[]`                       | List of hashtags                            |
| `keyword_matched`  | `String(255)`  | NULLABLE, INDEX                    | Which keyword matched this result           |
| `published_at`     | `DateTime(tz)` | NULLABLE                           | When the content was published              |
| `collected_at`     | `DateTime(tz)` | DEFAULT `now()`                    | When we scraped it                          |

### Table: `chat_sessions`

| Column       | Type           | Constraints                 | Description             |
| ------------ | -------------- | --------------------------- | ----------------------- |
| `id`         | `String(36)`   | PRIMARY KEY, UUID           | Auto-generated UUID     |
| `project_id` | `String(36)`   | FK → `projects.id`, CASCADE | Associated project      |
| `user_id`    | `String(36)`   | FK → `users.id`, CASCADE    | Session owner           |
| `created_at` | `DateTime(tz)` | DEFAULT `now()`             | Session start timestamp |

### Table: `chat_messages`

| Column       | Type           | Constraints                      | Description           |
| ------------ | -------------- | -------------------------------- | --------------------- |
| `id`         | `String(36)`   | PRIMARY KEY, UUID                | Auto-generated UUID   |
| `session_id` | `String(36)`   | FK → `chat_sessions.id`, CASCADE | Parent session        |
| `role`       | `String(20)`   | NOT NULL                         | `user` or `assistant` |
| `content`    | `Text`         | NOT NULL                         | Message text          |
| `created_at` | `DateTime(tz)` | DEFAULT `now()`                  | Message timestamp     |

### Relationships

```
users ──┬── 1:N ──► projects ──┬── 1:N ──► collected_data
        │                      │
        │                      └── 1:N ──► chat_sessions ── 1:N ──► chat_messages
        │
        └── 1:N ──► chat_sessions
```

- **Cascade delete**: Deleting a user removes all their projects, data, and chat history
- **Cascade delete**: Deleting a project removes all its collected_data and chat sessions
- **Cascade delete**: Deleting a chat session removes all its messages

---

## 8. Authentication System

### Flow

```
1. POST /api/auth/signup  →  { username, password }  →  JWT token + user info
2. POST /api/auth/login   →  { username, password }  →  JWT token + user info
3. All other endpoints     →  Authorization: Bearer <token>
```

### Password Hashing

- **Algorithm**: bcrypt via `passlib`
- **Function**: `hash_password(password)` → bcrypt hash
- **Verification**: `verify_password(plain, hashed)` → boolean

### JWT Token

| Property      | Value                                          |
| ------------- | ---------------------------------------------- |
| Algorithm     | HS256                                          |
| Expiry        | 24 hours (1440 minutes)                        |
| Payload       | `{ "sub": "<user_uuid>", "exp": <timestamp> }` |
| Header format | `Authorization: Bearer <token>`                |

### Validation Rules

| Field      | Rule                    |
| ---------- | ----------------------- |
| `username` | 3–50 characters, unique |
| `password` | Minimum 6 characters    |

### Auth Dependency

All protected endpoints use:

```python
current_user: User = Depends(get_current_user)
```

This dependency:

1. Extracts the Bearer token from the `Authorization` header
2. Decodes the JWT, extracts the `sub` (user ID)
3. Queries the database for the user
4. Raises `401 Unauthorized` if anything fails

### Signup Process Flowchart

```mermaid
flowchart TD
    A["Client: POST /api/auth/signup"] --> B["Receive {username, password}"]
    B --> C{Username length 3–50 chars?}
    C -- No --> D["400 Bad Request"]
    C -- Yes --> E{Password length ≥ 6 chars?}
    E -- No --> D
    E -- Yes --> F["Query DB: does username already exist?"]
    F --> G{Username taken?}
    G -- Yes --> H["400: Username already registered"]
    G -- No --> I["Hash password with bcrypt"]
    I --> J["Generate UUID for user ID"]
    J --> K["Insert new user into users table"]
    K --> L["Create JWT token with sub=user_id"]
    L --> M["Return {access_token, token_type, user}"]
```

### Login Process Flowchart

```mermaid
flowchart TD
    A["Client: POST /api/auth/login"] --> B["Receive {username, password}"]
    B --> C["Query DB: find user by username"]
    C --> D{User found?}
    D -- No --> E["401 Unauthorized: Invalid credentials"]
    D -- Yes --> F["Verify password against bcrypt hash"]
    F --> G{Password matches?}
    G -- No --> E
    G -- Yes --> H["Create JWT token with sub=user_id, exp=24h"]
    H --> I["Return {access_token, token_type, user}"]
```

### JWT Token Validation Flowchart (Every Protected Request)

```mermaid
flowchart TD
    A["Client sends request with\nAuthorization: Bearer <token>"] --> B["get_current_user() dependency invoked"]
    B --> C{Authorization header present?}
    C -- No --> D["401 Unauthorized"]
    C -- Yes --> E["Extract token from Bearer scheme"]
    E --> F["Decode JWT using JWT_SECRET_KEY + HS256"]
    F --> G{Token valid & not expired?}
    G -- No --> D
    G -- Yes --> H["Extract 'sub' (user_id) from payload"]
    H --> I["Query DB: find user by ID"]
    I --> J{User exists & is_active?}
    J -- No --> D
    J -- Yes --> K["Return User object to route handler"]
    K --> L["Route handler proceeds with current_user"]
```

---

## 9. API Endpoints Reference

**Base URL**: `http://localhost:8000` (or ngrok public URL)
**Interactive docs**: `http://localhost:8000/docs` (Swagger UI)

### Health Check

| Method | Path | Auth | Description                                       |
| ------ | ---- | ---- | ------------------------------------------------- |
| GET    | `/`  | No   | Returns `{"message": "TalkWatch API is running"}` |

### Authentication (`/api/auth`)

| Method | Path               | Auth   | Request Body                               | Response                                           |
| ------ | ------------------ | ------ | ------------------------------------------ | -------------------------------------------------- |
| POST   | `/api/auth/signup` | No     | `{ "username": "str", "password": "str" }` | `201` → `{ "access_token", "token_type", "user" }` |
| POST   | `/api/auth/login`  | No     | `{ "username": "str", "password": "str" }` | `200` → `{ "access_token", "token_type", "user" }` |
| GET    | `/api/auth/me`     | Bearer | —                                          | `200` → `{ "id", "username", "is_active" }`        |

### Projects (`/api/projects`)

| Method | Path                         | Auth   | Description                                    |
| ------ | ---------------------------- | ------ | ---------------------------------------------- |
| POST   | `/api/projects/`             | Bearer | Create project + trigger background collection |
| GET    | `/api/projects/`             | Bearer | List all projects for current user             |
| GET    | `/api/projects/{id}`         | Bearer | Get single project details                     |
| DELETE | `/api/projects/{id}`         | Bearer | Delete project + all its data                  |
| POST   | `/api/projects/{id}/collect` | Bearer | Re-trigger data collection                     |

#### Project Create Body

```json
{
  "name": "string (required)",
  "description": "string (optional)",
  "keywords": ["keyword1", "keyword2"],
  "platforms": ["twitter", "instagram", "google"],
  "timeframe_type": "last_7_days",
  "start_date": "2026-02-01",
  "end_date": "2026-03-01"
}
```

#### Validation Rules

| Field                     | Rule                                                                             |
| ------------------------- | -------------------------------------------------------------------------------- |
| `name`                    | Required string                                                                  |
| `keywords`                | Non-empty list, each keyword trimmed                                             |
| `platforms`               | Non-empty list, only `twitter`, `instagram`, `google` allowed                    |
| `timeframe_type`          | One of: `last_24_hours`, `last_7_days`, `last_30_days`, `last_90_days`, `custom` |
| `start_date` / `end_date` | Required only when `timeframe_type = "custom"`, start must be before end         |

### Data (`/api/projects/{project_id}/data`)

| Method | Path          | Auth   | Params                                     | Description                                    |
| ------ | ------------- | ------ | ------------------------------------------ | ---------------------------------------------- |
| GET    | `/data/`      | Bearer | `page`, `page_size`, `platform`, `keyword` | Paginated collected data with optional filters |
| GET    | `/data/stats` | Bearer | —                                          | Aggregated statistics for charts               |

#### Query Parameters for `/data/`

| Param       | Type   | Default | Range                          | Description               |
| ----------- | ------ | ------- | ------------------------------ | ------------------------- |
| `page`      | int    | 1       | ≥ 1                            | Page number               |
| `page_size` | int    | 20      | 1–100                          | Items per page            |
| `platform`  | string | null    | `twitter`/`instagram`/`google` | Filter by platform        |
| `keyword`   | string | null    | —                              | Filter by matched keyword |

#### Stats Response Structure (for charts)

```json
{
  "total_posts": 150,
  "platform_distribution": [
    { "name": "twitter", "value": 80 },
    { "name": "instagram", "value": 50 },
    { "name": "google", "value": 20 }
  ],
  "daily_trend": [
    { "date": "2026-03-01", "count": 12 },
    { "date": "2026-03-02", "count": 25 }
  ],
  "keyword_distribution": [
    { "name": "AI", "value": 90 },
    { "name": "ChatGPT", "value": 60 }
  ],
  "engagement": {
    "total_likes": 5400,
    "total_comments": 800,
    "total_shares": 300,
    "total_views": 12000,
    "avg_likes": 36.0,
    "avg_comments": 5.3
  },
  "top_authors": [{ "username": "techcrunch", "count": 8, "total_likes": 450 }]
}
```

### Chat (`/api/projects/{project_id}/chat`)

| Method | Path                   | Auth   | Description                    |
| ------ | ---------------------- | ------ | ------------------------------ |
| POST   | `/chat/`               | Bearer | Send message → get LLM reply   |
| GET    | `/chat/sessions`       | Bearer | List chat sessions for project |
| GET    | `/chat/sessions/{sid}` | Bearer | Get full message history       |
| DELETE | `/chat/sessions/{sid}` | Bearer | Delete chat session            |

#### Send Message Body

```json
{
  "message": "What are the main trends in the data?",
  "session_id": null
}
```

- If `session_id` is `null`, a new chat session is created automatically
- If `session_id` is provided, the message is added to that session's history

### Project Creation Flowchart

```mermaid
flowchart TD
    A["Client: POST /api/projects/"] --> B["Authenticate via JWT (get_current_user)"]
    B --> C{Token valid?}
    C -- No --> D["401 Unauthorized"]
    C -- Yes --> E["Validate request body (ProjectCreate schema)"]
    E --> F{Validation passes?}
    F -- No --> G["422 Unprocessable Entity"]
    F -- Yes --> H["Generate UUID for project"]
    H --> I["Save project to DB with status=pending"]
    I --> J["Add background task: run_collection()"]
    J --> K["Return 201 + ProjectResponse immediately"]
    K --> L["(Background) Collection starts asynchronously"]
```

### Project Deletion Flowchart

```mermaid
flowchart TD
    A["Client: DELETE /api/projects/{id}"] --> B["Authenticate via JWT"]
    B --> C["Query project by ID"]
    C --> D{Project exists?}
    D -- No --> E["404 Not Found"]
    D -- Yes --> F{Project belongs to current user?}
    F -- No --> E
    F -- Yes --> G["CASCADE DELETE triggers"]
    G --> H["Delete all collected_data for project"]
    G --> I["Delete all chat_sessions + messages"]
    H --> J["Delete project record"]
    I --> J
    J --> K["Return 200 OK"]
```

### Data Query Flowchart

```mermaid
flowchart TD
    A["Client: GET /data/?page=1&page_size=20"] --> B["Authenticate via JWT"]
    B --> C["Verify project belongs to user"]
    C --> D{Filters provided?}
    D -- Yes platform --> E["Add WHERE platform = ?"]
    D -- Yes keyword --> F["Add WHERE keyword_matched = ?"]
    D -- No filters --> G["No extra WHERE clauses"]
    E --> H["Execute COUNT query for total"]
    F --> H
    G --> H
    H --> I["Execute SELECT with LIMIT/OFFSET"]
    I --> J["Calculate total_pages = ceil(total / page_size)"]
    J --> K["Return {data, total, page, total_pages}"]
```

---

## 10. Data Collection Pipeline

### Trigger Flow

```
User creates project
       │
       ▼
POST /api/projects/  ──► Save to DB  ──► BackgroundTasks.add_task(run_collection)
                              │
                              ▼
                     project.status = "pending"
                              │
                              ▼ (background)
                     project.status = "collecting"
                              │
                              ▼
              ┌───────────────┼───────────────┐
              ▼               ▼               ▼
         [Twitter]       [Instagram]       [Google]
         per keyword     per keyword      per keyword
              │               │               │
              ▼               ▼               ▼
          Save to         Save to         Save to
        collected_data  collected_data  collected_data
              │               │               │
              └───────────────┼───────────────┘
                              ▼
                     project.status = "completed"
                     (or "failed" on error)
```

### Data Collection Orchestrator Flowchart

```mermaid
flowchart TD
    A["run_collection(project_id) triggered"] --> B["Open new async DB session"]
    B --> C["Load project from DB"]
    C --> D["Set project.status = collecting"]
    D --> E["Resolve timeframe → start_date, end_date"]
    E --> F{timeframe_type?}
    F -- last_24_hours --> G["start = now - 24h"]
    F -- last_7_days --> H["start = now - 7d"]
    F -- last_30_days --> I["start = now - 30d"]
    F -- last_90_days --> J["start = now - 90d"]
    F -- custom --> K["start = project.start_date\nend = project.end_date"]
    G & H & I & J & K --> L["Loop: for each platform in project.platforms"]
    L --> M{Which platform?}
    M -- twitter --> N["call collect_twitter()"]
    M -- instagram --> O["call collect_instagram()"]
    M -- google --> P["call collect_google()"]
    N & O & P --> Q["Loop: for each keyword in project.keywords"]
    Q --> R["Call Apify actor with keyword + dates"]
    R --> S["Map response → CollectedData records"]
    S --> T["Bulk insert into collected_data table"]
    T --> U{More keywords?}
    U -- Yes --> Q
    U -- No --> V{More platforms?}
    V -- Yes --> L
    V -- No --> W["Set project.status = completed"]
    W --> X["Commit & close session"]

    R -- Error --> Y["Log error, continue to next keyword"]
    Y --> U
```

### Twitter Collection Flowchart

```mermaid
flowchart TD
    A["collect_twitter(keywords, start_date, end_date, project_id)"] --> B["For each keyword"]
    B --> C["Build search query:\nkeyword since:YYYY-MM-DD until:YYYY-MM-DD"]
    C --> D["Prepare Apify run_input:\n actor: apify/twitter-scraper\n searchTerms: [query]\n searchMode: live\n maxTweets: 50"]
    D --> E["Call Apify via asyncio.to_thread()"]
    E --> F{Apify returns results?}
    F -- No --> G["Return empty list for this keyword"]
    F -- Yes --> H["For each tweet in results"]
    H --> I["Map fields:\n text → content\n url → url\n author.userName → author_username\n likeCount → likes\n retweetCount → shares"]
    I --> J["Detect post_type: tweet or retweet"]
    J --> K["Extract hashtags, media URLs"]
    K --> L["Create CollectedData object"]
    L --> M{More tweets?}
    M -- Yes --> H
    M -- No --> N["Return list of CollectedData objects"]
```

### Instagram Collection Flowchart

```mermaid
flowchart TD
    A["collect_instagram(keywords, start_date, end_date, project_id)"] --> B["For each keyword"]
    B --> C["Clean keyword: remove # and spaces, lowercase"]
    C --> D["Prepare Apify run_input:\n actor: apify/instagram-hashtag-scraper\n hashtags: [cleaned_keyword]\n resultsType: recent\n resultsLimit: 50"]
    D --> E["Call Apify via asyncio.to_thread()"]
    E --> F{Apify returns results?}
    F -- No --> G["Return empty list for this keyword"]
    F -- Yes --> H["For each post in results"]
    H --> I{Post has timestamp?}
    I -- Yes --> J{Within date range?}
    J -- No --> K["Skip this post (date filter)"]
    J -- Yes --> L["Map fields:\n caption → content\n ownerUsername → author_username\n likesCount → likes\n commentsCount → comments"]
    I -- No --> L
    L --> M["Extract media: displayUrl + childPosts"]
    M --> N["Create CollectedData object"]
    N --> O{More posts?}
    O -- Yes --> H
    O -- No --> P["Return list of CollectedData objects"]
```

### Google Collection Flowchart

```mermaid
flowchart TD
    A["collect_google(keywords, start_date, end_date, project_id)"] --> B["For each keyword"]
    B --> C["Build search query:\nkeyword after:YYYY-MM-DD before:YYYY-MM-DD"]
    C --> D["Prepare Apify run_input:\n actor: apify/google-search-scraper\n queries: [query]\n maxPagesPerQuery: 1\n resultsPerPage: 10\n languageCode: en"]
    D --> E["Call Apify via asyncio.to_thread()"]
    E --> F{Apify returns results?}
    F -- No --> G["Return empty list for this keyword"]
    F -- Yes --> H["For each organic result"]
    H --> I["Generate platform_post_id = MD5(url)"]
    I --> J["Map fields:\n title → author_name\n description → content\n url → url\n domain → author_username"]
    J --> K["Set post_type = search_result"]
    K --> L["Create CollectedData object"]
    L --> M{More results?}
    M -- Yes --> H
    M -- No --> N["Return list of CollectedData objects"]
```

### Timeframe Resolution

| `timeframe_type` | Date Range Calculation                              |
| ---------------- | --------------------------------------------------- |
| `last_24_hours`  | `now - 24 hours` → `now`                            |
| `last_7_days`    | `now - 7 days` → `now`                              |
| `last_30_days`   | `now - 30 days` → `now`                             |
| `last_90_days`   | `now - 90 days` → `now`                             |
| `custom`         | `start_date 00:00:00 UTC` → `end_date 23:59:59 UTC` |

### Platform-Specific Details

#### Twitter (`apify/twitter-scraper`)

| Setting            | Value                                                                                                               |
| ------------------ | ------------------------------------------------------------------------------------------------------------------- |
| Actor              | `apify/twitter-scraper`                                                                                             |
| Search mode        | `live`                                                                                                              |
| Max tweets/keyword | 50                                                                                                                  |
| Date filtering     | Built into search query: `keyword since:YYYY-MM-DD until:YYYY-MM-DD`                                                |
| Fields mapped      | text, url, media, author (userName, name, profilePicture), likeCount, replyCount, retweetCount, viewCount, hashtags |
| Post types         | `tweet` or `retweet`                                                                                                |

#### Instagram (`apify/instagram-hashtag-scraper`)

| Setting               | Value                                                                                                                         |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| Actor                 | `apify/instagram-hashtag-scraper`                                                                                             |
| Results type          | `recent`                                                                                                                      |
| Results limit/keyword | 50                                                                                                                            |
| Date filtering        | Post-collection filter (Apify doesn't support date params for hashtag scraping)                                               |
| Keyword handling      | Keyword stripped of `#` and spaces, lowercased                                                                                |
| Fields mapped         | caption, url, displayUrl, childPosts, type, ownerUsername, ownerFullName, likesCount, commentsCount, videoViewCount, hashtags |
| Post types            | Original `type` field from Instagram (e.g., `Image`, `Video`, `Sidecar`)                                                      |

#### Google (`apify/google-search-scraper`)

| Setting           | Value                                                                           |
| ----------------- | ------------------------------------------------------------------------------- |
| Actor             | `apify/google-search-scraper`                                                   |
| Max pages/keyword | 1                                                                               |
| Results per page  | 10                                                                              |
| Language          | `en`                                                                            |
| Date filtering    | Built into query: `keyword after:YYYY-MM-DD before:YYYY-MM-DD`                  |
| Fields mapped     | title → `author_name`, description → `content`, url, domain → `author_username` |
| Post type         | Always `search_result`                                                          |
| ID generation     | MD5 hash of URL                                                                 |

### Apify Integration Pattern

All three collectors use the same async pattern:

```python
# Apify client is synchronous, so we wrap it in asyncio.to_thread()
def _run(inp=run_input):
    client = ApifyClient(token=settings.APIFY_API_TOKEN)
    run = client.actor(ACTOR_ID).call(run_input=inp)
    return list(client.dataset(run["defaultDatasetId"]).iterate_items())

items = await asyncio.to_thread(_run)
```

### Apify Free Tier Budget

| Resource        | Limit                                     |
| --------------- | ----------------------------------------- |
| Monthly credits | $5.00                                     |
| Account         | Single account for all 3 platforms        |
| Credit pool     | Shared — all actors draw from the same $5 |

---

## 11. LLM Chat System

### Architecture

```
User sends message
       │
       ▼
Load conversation history from DB
       │
       ▼
Build context from project data:
  - Project name, description, keywords, platforms
  - Total posts count
  - Platform breakdown
  - 50 most recent posts (content preview + engagement)
       │
       ▼
Try Gemini 2.0 Flash  ──(fail)──► Try Groq Llama 3.3 70B
       │                                    │
       ▼                                    ▼
Save assistant reply to DB            Save assistant reply to DB
       │
       ▼
Return response to client
```

### LLM Chat Full Process Flowchart

```mermaid
flowchart TD
    A["Client: POST /chat/ with {message, session_id}"]
    A --> B["Authenticate via JWT"]
    B --> C["Verify project belongs to user"]
    C --> D{session_id provided?}
    D -- No --> E["Create new ChatSession in DB"]
    D -- Yes --> F["Load existing ChatSession"]
    E --> G["Save user message to chat_messages"]
    F --> G
    G --> H["Load conversation history from DB\n(all previous messages in session)"]
    H --> I["Build project context"]
    I --> I1["Load project metadata:\nname, description, keywords, platforms"]
    I1 --> I2["Query collected_data:\nCOUNT by platform"]
    I2 --> I3["Load 50 most recent posts:\ncontent preview + engagement metrics"]
    I3 --> I4["Format context as structured text block"]
    I4 --> J{GEMINI_API_KEY set?}
    J -- Yes --> K["Send to Gemini 2.0 Flash:\nsystem_prompt + context + history + message"]
    K --> L{Gemini response OK?}
    L -- Yes --> Q["Save assistant reply to chat_messages"]
    L -- No --> M{GROQ_API_KEY set?}
    J -- No --> M
    M -- Yes --> N["Send to Groq Llama 3.3 70B:\ntemp=0.3, max_tokens=1024"]
    N --> O{Groq response OK?}
    O -- Yes --> Q
    O -- No --> P["500 Error: LLM generation failed"]
    M -- No --> P
    Q --> R["Return {response, session_id, message_id}"]
```

### LLM Context Building Flowchart

```mermaid
flowchart TD
    A["build_context(project_id)"] --> B["Query project from DB"]
    B --> C["Format header:\nPROJECT, DESCRIPTION, KEYWORDS, PLATFORMS"]
    C --> D["Query: COUNT(*) from collected_data\nwhere project_id = ?"]
    D --> E["Query: COUNT(*) GROUP BY platform"]
    E --> F["Format PLATFORM BREAKDOWN section"]
    F --> G["Query: SELECT * from collected_data\nORDER BY collected_at DESC LIMIT 50"]
    G --> H["Format each post as:\n[platform] @author | content_preview | likes, comments"]
    H --> I["Combine all sections into\nfinal context string"]
    I --> J["Return context to LLM caller"]
```

### Context Building

The LLM receives project data as a formatted text block:

```
PROJECT: AI Industry Monitor
DESCRIPTION: Track AI industry trends
KEYWORDS: artificial intelligence, ChatGPT, LLM
PLATFORMS: twitter, instagram, google
TIMEFRAME: last_7_days
TOTAL POSTS COLLECTED: 150

PLATFORM BREAKDOWN:
  - twitter: 80 posts
  - instagram: 50 posts
  - google: 20 posts

SAMPLE DATA (most recent):
1. [twitter] @techcrunch | OpenAI announces new model... | 245 likes, 32 comments
2. [instagram] @ai_daily | Check out this amazing AI art... | 1200 likes, 45 comments
...
```

- Maximum **50 posts** loaded into context to stay within token limits
- Posts are ordered by `collected_at` descending (most recent first)

### LLM Provider Configuration

| Provider | Model                     | Temperature | Max Tokens  |
| -------- | ------------------------- | ----------- | ----------- |
| Gemini   | `gemini-2.0-flash`        | — (default) | — (default) |
| Groq     | `llama-3.3-70b-versatile` | 0.3         | 1024        |

### Fallback Strategy

1. If `GEMINI_API_KEY` is set → try Gemini first
2. If Gemini fails or key not set → try Groq (if `GROQ_API_KEY` is set)
3. If neither key is set → raise error: `"No LLM API key configured"`

---

## 12. Stats & Visualization Data

The `/data/stats` endpoint returns pre-aggregated data designed for direct use with frontend charting libraries (Chart.js, Recharts, etc.).

### Stat Types & Suggested Chart Types

| Data                    | Schema                                                                                | Suggested Chart              |
| ----------------------- | ------------------------------------------------------------------------------------- | ---------------------------- |
| `platform_distribution` | `[{ name, value }]`                                                                   | Pie chart / Donut chart      |
| `daily_trend`           | `[{ date, count }]`                                                                   | Line chart / Area chart      |
| `keyword_distribution`  | `[{ name, value }]`                                                                   | Bar chart / Pie chart        |
| `engagement`            | `{ total_likes, total_comments, total_shares, total_views, avg_likes, avg_comments }` | Summary cards / Bar chart    |
| `top_authors`           | `[{ username, count, total_likes }]`                                                  | Horizontal bar chart / Table |

### SQL Queries Behind Stats

| Stat                    | SQL Operation                                                 |
| ----------------------- | ------------------------------------------------------------- |
| `total_posts`           | `COUNT(*)` where `project_id = ?`                             |
| `platform_distribution` | `GROUP BY platform` with `COUNT`                              |
| `daily_trend`           | `CAST(published_at AS DATE)`, `GROUP BY`, `ORDER BY` day      |
| `keyword_distribution`  | `GROUP BY keyword_matched` with `COUNT`                       |
| `engagement`            | `SUM` and `AVG` on likes, comments, shares, views             |
| `top_authors`           | `GROUP BY author_username`, `ORDER BY COUNT DESC`, `LIMIT 10` |

### Stats Aggregation Flowchart

```mermaid
flowchart TD
    A["Client: GET /data/stats"] --> B["Authenticate via JWT"]
    B --> C["Verify project belongs to user"]
    C --> D["Query 1: COUNT(*) → total_posts"]
    D --> E["Query 2: GROUP BY platform → platform_distribution"]
    E --> F["Query 3: CAST published_at AS DATE,\nGROUP BY date → daily_trend"]
    F --> G["Query 4: GROUP BY keyword_matched\n→ keyword_distribution"]
    G --> H["Query 5: SUM/AVG likes, comments,\nshares, views → engagement"]
    H --> I["Query 6: GROUP BY author_username,\nORDER BY COUNT DESC LIMIT 10\n→ top_authors"]
    I --> J["Assemble StatsResponse object"]
    J --> K["Return JSON — ready for charts"]
```

### Stats to Frontend Charts Flowchart

```mermaid
flowchart LR
    A["GET /data/stats"] --> B["StatsResponse JSON"]
    B --> C["platform_distribution\n→ Pie / Donut Chart"]
    B --> D["daily_trend\n→ Line / Area Chart"]
    B --> E["keyword_distribution\n→ Bar Chart"]
    B --> F["engagement\n→ Summary Cards"]
    B --> G["top_authors\n→ Horizontal Bar / Table"]
```

---

## 13. Ngrok Configuration

### Purpose

Ngrok creates a secure public tunnel to your local development server, allowing a frontend developer on a different machine to call your backend API without deploying it.

### Setup

1. Create a free account at [ngrok.com](https://ngrok.com)
2. Copy your Authtoken from the ngrok dashboard
3. Add to `.env`:
   ```env
   NGROK_AUTH_TOKEN=your_token_here
   USE_NGROK=true
   ```
4. Run `python run.py`

### How It Works

```python
# In run.py — executed BEFORE uvicorn starts
if settings.USE_NGROK and settings.NGROK_AUTH_TOKEN:
    from pyngrok import ngrok
    ngrok.set_auth_token(settings.NGROK_AUTH_TOKEN)
    tunnel = ngrok.connect(8000)
    # Prints: https://xxxx-xx-xx-xx-xx.ngrok-free.app
```

### Output Example

```
==================================================
  NGROK PUBLIC URL: https://d13a-103-21-44-8.ngrok-free.app
  API Docs:        https://d13a-103-21-44-8.ngrok-free.app/docs
==================================================

INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Important Notes

| Item           | Detail                                                           |
| -------------- | ---------------------------------------------------------------- |
| URL changes    | Free ngrok URLs change every time you restart                    |
| CORS           | Already set to `allow_origins=["*"]` so any frontend can connect |
| Rate limits    | Free tier: 20 connections/minute                                 |
| No code change | Frontend just needs to swap `localhost:8000` with the ngrok URL  |

### Ngrok Tunnel Setup Flowchart

```mermaid
flowchart TD
    A["python run.py"] --> B{"settings.USE_NGROK == true?"}
    B -- No --> C["Skip ngrok — local only"]
    C --> D["Start Uvicorn on 0.0.0.0:8000"]
    B -- Yes --> E{"NGROK_AUTH_TOKEN set?"}
    E -- No --> F["Print warning: no auth token"]
    F --> D
    E -- Yes --> G["Import pyngrok"]
    G --> H["ngrok.set_auth_token(token)"]
    H --> I["tunnel = ngrok.connect(8000)"]
    I --> J{"Tunnel created successfully?"}
    J -- No --> K["Print error, continue without tunnel"]
    K --> D
    J -- Yes --> L["Extract public URL from tunnel"]
    L --> M["Print banner:\n NGROK PUBLIC URL: https://xxxx.ngrok-free.app\n API Docs: https://xxxx.ngrok-free.app/docs"]
    M --> D
    D --> N["Server running — ready for requests"]
    N --> O["Frontend dev uses ngrok URL\n instead of localhost:8000"]
```

---

## 14. Dependency Reference

### `requirements.txt` (13 packages)

| Package                     | Version | Category  | Purpose                     |
| --------------------------- | ------- | --------- | --------------------------- |
| `fastapi`                   | 0.115.0 | Framework | Async web API framework     |
| `uvicorn[standard]`         | 0.30.0  | Server    | ASGI server with hot reload |
| `sqlalchemy[asyncio]`       | 2.0.35  | Database  | Async ORM                   |
| `asyncpg`                   | 0.30.0  | Database  | PostgreSQL async driver     |
| `passlib[bcrypt]`           | 1.7.4   | Auth      | Password hashing            |
| `python-jose[cryptography]` | 3.3.0   | Auth      | JWT token handling          |
| `python-multipart`          | 0.0.12  | Auth      | Form data parsing (OAuth2)  |
| `pydantic-settings`         | 2.5.0   | Config    | .env file loading           |
| `httpx`                     | 0.27.0  | HTTP      | Async HTTP client           |
| `apify-client`              | 1.8.0   | Scraping  | Apify actor API client      |
| `google-generativeai`       | 0.8.0   | LLM       | Google Gemini SDK           |
| `groq`                      | 0.11.0  | LLM       | Groq API client             |
| `pyngrok`                   | 7.2.0   | Tunneling | ngrok integration           |

---

## 15. Setup & Run Instructions

### Prerequisites

- Python 3.11+
- Docker Desktop (for PostgreSQL)
- Git

### Step-by-Step

```bash
# 1. Clone repository
git clone https://github.com/nithadya/Social-Media-Data-Pipeline.git
cd Social-Media-Data-Pipeline

# 2. Start PostgreSQL container
cd backend
docker compose up -d

# 3. Create Python virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS/Linux

# 4. Install dependencies
pip install -r requirements.txt

# 5. Configure environment
copy .env.example .env
# Edit .env — add your APIFY_API_TOKEN and at least one LLM key

# 6. Start the server
python run.py
```

### Verify It Works

1. Open `http://localhost:8000` → should return `{"message": "TalkWatch API is running"}`
2. Open `http://localhost:8000/docs` → Swagger UI with all endpoints
3. Sign up via POST `/api/auth/signup`
4. Create a project with keywords and platforms
5. Check project status — should move from `pending` → `collecting` → `completed`
6. View collected data and stats

### Docker Commands Reference

```bash
docker compose up -d        # Start PostgreSQL in background
docker compose down          # Stop PostgreSQL
docker compose down -v       # Stop + delete all data
docker compose logs          # View PostgreSQL logs
```

### Ngrok Quick Start

```bash
# In .env:
USE_NGROK=true
NGROK_AUTH_TOKEN=your_token

# Then just:
python run.py
# Public URL prints in terminal — share with frontend dev
```

---

_This document covers the complete configuration of the TalkWatch MVP backend. For data acquisition research details, see `DATA_ACQUISITION_GUIDE.md`. For the development task plan, see `BACKEND_TASK_PLAN_12_DAYS.md`._
