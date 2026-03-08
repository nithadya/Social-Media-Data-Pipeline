# TalkWatch Backend

Social media monitoring & analytics API built with **FastAPI + PostgreSQL**.

> Full technical reference: [`docs/PROJECT_CONFIGURATION.md`](../docs/PROJECT_CONFIGURATION.md)

---

## Tech Stack

| Technology          | Purpose                                      |
| ------------------- | -------------------------------------------- |
| **FastAPI** 0.115.0 | Async Python web framework                   |
| **PostgreSQL 16**   | Database (Docker container)                  |
| **SQLAlchemy 2.0**  | Async ORM with asyncpg driver                |
| **pgAdmin 4**       | Database GUI (Docker container)              |
| **Apify**           | Data collection — Twitter, Instagram, Google |
| **Gemini / Groq**   | LLM chat with collected data                 |
| **pyngrok**         | Expose local server via ngrok tunnel         |

---

## Prerequisites

Before you start, make sure you have these installed on your machine:

| Software           | Required Version | Download Link                                   |
| ------------------ | ---------------- | ----------------------------------------------- |
| **Python**         | 3.11 or higher   | https://www.python.org/downloads/               |
| **Docker Desktop** | Latest           | https://www.docker.com/products/docker-desktop/ |
| **Git**            | Latest           | https://git-scm.com/downloads                   |

> **Important:** During Python installation, check **"Add Python to PATH"**

### Verify installations (open terminal):

```bash
python --version       # Should show Python 3.11+
docker --version       # Should show Docker version
git --version          # Should show git version
```

---

## Step-by-Step Setup Guide

### Step 1 — Clone the Repository

```bash
git clone https://github.com/nithadya/Social-Media-Data-Pipeline.git
cd Social-Media-Data-Pipeline
```

---

### Step 2 — Start Database (PostgreSQL + pgAdmin)

Docker Compose creates 2 containers:

- **PostgreSQL 16** — the database (port `5432`)
- **pgAdmin 4** — database GUI tool (port `5050`)

```bash
cd backend
docker compose up -d
```

#### Verify containers are running:

```bash
docker ps
```

You should see:

| Container           | Image              | Port         | Status |
| ------------------- | ------------------ | ------------ | ------ |
| `talkwatch_db`      | postgres:16-alpine | 0.0.0.0:5432 | Up     |
| `talkwatch_pgadmin` | dpage/pgadmin4     | 0.0.0.0:5050 | Up     |

#### Database credentials (auto-created by Docker):

| Setting  | Value          |
| -------- | -------------- |
| Host     | `localhost`    |
| Port     | `5432`         |
| User     | `talkwatch`    |
| Password | `talkwatch123` |
| Database | `talkwatch_db` |

> **Note:** The first time you run `docker compose up -d`, Docker will pull the images automatically if they don't exist locally. The database and user are created automatically — no manual SQL needed.

---

### Step 3 — Access pgAdmin (Optional — Database GUI)

1. Open browser: **http://localhost:5050**
2. Login with:
   - **Email:** `admin@talkwatch.com`
   - **Password:** `admin`
3. Add a new server connection:
   - **Name:** `TalkWatch` (any name)
   - **Host:** `db` (Docker internal hostname, NOT `localhost`)
   - **Port:** `5432`
   - **Username:** `talkwatch`
   - **Password:** `talkwatch123`
4. Now you can browse tables, run SQL queries, and view data visually

---

### Step 4 — Create Python Virtual Environment

```bash
# Make sure you're in the backend/ folder
cd backend

# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate          # Windows (CMD / PowerShell)
# source venv/bin/activate     # macOS / Linux
```

> Your terminal prompt should now show `(venv)` at the beginning.

---

### Step 5 — Install Python Dependencies

```bash
pip install -r requirements.txt
```

This installs 13 packages:

| Package                     | Purpose                  |
| --------------------------- | ------------------------ |
| `fastapi`                   | Web API framework        |
| `uvicorn[standard]`         | ASGI server              |
| `sqlalchemy[asyncio]`       | Async ORM                |
| `asyncpg`                   | PostgreSQL async driver  |
| `passlib[bcrypt]`           | Password hashing         |
| `python-jose[cryptography]` | JWT token handling       |
| `python-multipart`          | Form data parsing        |
| `pydantic-settings`         | `.env` file loading      |
| `httpx`                     | Async HTTP client        |
| `apify-client`              | Apify API client         |
| `google-generativeai`       | Google Gemini LLM SDK    |
| `groq`                      | Groq LLM API client      |
| `pyngrok`                   | ngrok tunnel integration |

---

### Step 6 — Get Your API Keys

You need API keys from 3 services. All are **free tier**.

#### 6.1 — Apify API Token (Required for data collection)

1. Go to https://console.apify.com/sign-up — create a free account
2. After login, go to **Settings → Integrations**  
   (direct link: https://console.apify.com/account/integrations)
3. Copy your **Personal API Token**
4. Free tier gives **$5/month** of credits — shared across all 3 platforms

#### 6.2 — Google Gemini API Key (Required for LLM chat — Primary)

1. Go to https://aistudio.google.com/apikey
2. Click **"Create API key"**
3. Select or create a Google Cloud project
4. Copy the generated API key
5. Free tier: **15 requests/minute**, **1,500 requests/day**

#### 6.3 — Groq API Key (Optional — Fallback LLM)

1. Go to https://console.groq.com/keys
2. Create a free account
3. Click **"Create API Key"**
4. Copy the key
5. Free tier: **30 requests/minute**

> **Minimum requirement:** You need the Apify token + at least one LLM key (Gemini or Groq)

#### 6.4 — Ngrok Auth Token (Optional — for remote frontend access)

1. Go to https://dashboard.ngrok.com/signup — create a free account
2. After login, go to **"Your Authtoken"** page
3. Copy the token
4. Only needed if a frontend developer needs to connect from another machine

---

### Step 7 — Configure Environment Variables (`.env` file)

```bash
# Copy the template
copy .env.example .env        # Windows
# cp .env.example .env        # macOS / Linux
```

Open `.env` in your editor and fill in your keys:

```env
# ── Database (keep as-is — matches docker-compose.yml) ──
DATABASE_URL=postgresql+asyncpg://talkwatch:talkwatch123@localhost:5432/talkwatch_db

# ── JWT Authentication (change the secret for security) ──
JWT_SECRET_KEY=your-super-secret-key-change-this
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=1440

# ── Apify (paste your token from Step 6.1) ──
APIFY_API_TOKEN=apify_api_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# ── LLM Chat (paste key from Step 6.2 and/or 6.3) ──
GEMINI_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
GROQ_API_KEY=gsk_XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

# ── Ngrok (optional — from Step 6.4) ──
NGROK_AUTH_TOKEN=
USE_NGROK=false
```

#### Environment Variable Reference

| Variable             | Required | Default                | What it does                                        |
| -------------------- | -------- | ---------------------- | --------------------------------------------------- |
| `DATABASE_URL`       | Yes      | _(in .env.example)_    | PostgreSQL connection string — matches Docker setup |
| `JWT_SECRET_KEY`     | Yes      | `change-this-secret..` | Secret key for signing JWT tokens                   |
| `JWT_ALGORITHM`      | No       | `HS256`                | JWT signing algorithm                               |
| `JWT_EXPIRE_MINUTES` | No       | `1440` (24 hours)      | How long a login token lasts                        |
| `APIFY_API_TOKEN`    | Yes\*    | `""`                   | Apify token — needed for data collection            |
| `GEMINI_API_KEY`     | Yes\*\*  | `""`                   | Google Gemini key — primary LLM for chat            |
| `GROQ_API_KEY`       | Yes\*\*  | `""`                   | Groq key — fallback LLM if Gemini fails             |
| `NGROK_AUTH_TOKEN`   | No       | `""`                   | ngrok token — only if you need public URL           |
| `USE_NGROK`          | No       | `false`                | Set `true` to create ngrok tunnel on startup        |

> \*Required for data collection to work  
> \*\*At least one LLM key required for chat feature to work

---

### Step 8 — Run the Server

```bash
python run.py
```

#### Expected output:

```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Application startup complete.
```

#### What happens on startup:

1. Loads `.env` file via `pydantic-settings`
2. Checks if `USE_NGROK=true` → creates tunnel (if enabled)
3. Starts Uvicorn ASGI server on port `8000`
4. FastAPI lifespan triggers `init_db()`
5. SQLAlchemy connects to PostgreSQL
6. Creates all tables automatically (if they don't exist): `users`, `projects`, `collected_data`, `chat_sessions`, `chat_messages`
7. Server is ready to accept requests

---

### Step 9 — Verify Everything Works

#### 9.1 — Health check

Open browser: **http://localhost:8000**

Expected response:

```json
{ "message": "TalkWatch API is running" }
```

#### 9.2 — API documentation (Swagger UI)

Open browser: **http://localhost:8000/docs**

This shows all endpoints with a "Try it out" button for each one.

#### 9.3 — Test signup

In Swagger UI or using `curl`:

```bash
curl -X POST http://localhost:8000/api/auth/signup ^
  -H "Content-Type: application/json" ^
  -d "{\"username\": \"testuser\", \"password\": \"test123\"}"
```

Expected response:

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "user": {
    "id": "a1b2c3d4-...",
    "username": "testuser",
    "is_active": true
  }
}
```

#### 9.4 — Check database tables (pgAdmin)

1. Open http://localhost:5050
2. Navigate to: TalkWatch → Databases → talkwatch_db → Schemas → public → Tables
3. You should see 5 tables: `users`, `projects`, `collected_data`, `chat_sessions`, `chat_messages`

---

### Step 10 — Expose via Ngrok (Optional)

If you need a frontend developer on another machine to connect to your backend:

1. Edit `.env`:

   ```env
   USE_NGROK=true
   NGROK_AUTH_TOKEN=your_ngrok_token_here
   ```

2. Restart the server:

   ```bash
   python run.py
   ```

3. Terminal will show:

   ```
   ==================================================
     NGROK PUBLIC URL: https://d13a-103-21-44-8.ngrok-free.app
     API Docs:        https://d13a-103-21-44-8.ngrok-free.app/docs
   ==================================================
   ```

4. Share the ngrok URL with your frontend developer — they use it instead of `localhost:8000`

> **Note:** Free ngrok URLs change every time you restart. CORS is set to `allow_origins=["*"]` so any frontend can connect.

---

## How It All Works (Summary)

```
┌─────────────────────────────────────────────────────────┐
│                     YOUR WORKFLOW                        │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  1. Sign up / Login  →  get JWT token                   │
│                                                          │
│  2. Create Project:                                      │
│     → Pick keywords: ["AI", "ChatGPT"]                  │
│     → Pick platforms: ["twitter", "instagram", "google"] │
│     → Pick timeframe: "last_7_days"                     │
│                                                          │
│  3. System automatically:                                │
│     → Calls Apify actors for each platform + keyword    │
│     → Saves all collected data to PostgreSQL             │
│     → Status: pending → collecting → completed          │
│                                                          │
│  4. View data:                                           │
│     → GET /data/       → paginated posts list           │
│     → GET /data/stats  → chart-ready statistics         │
│                                                          │
│  5. Chat with AI:                                        │
│     → POST /chat/ with your question                    │
│     → LLM reads your project data as context            │
│     → Returns intelligent analysis                      │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## API Endpoints

### Auth (`/api/auth`)

| Method | Endpoint           | Auth | Description              |
| ------ | ------------------ | ---- | ------------------------ |
| POST   | `/api/auth/signup` | No   | Create account → get JWT |
| POST   | `/api/auth/login`  | No   | Login → get JWT          |
| GET    | `/api/auth/me`     | JWT  | Get current user info    |

### Projects (`/api/projects`)

| Method | Endpoint                     | Auth | Description                              |
| ------ | ---------------------------- | ---- | ---------------------------------------- |
| POST   | `/api/projects/`             | JWT  | Create project + trigger data collection |
| GET    | `/api/projects/`             | JWT  | List all your projects                   |
| GET    | `/api/projects/{id}`         | JWT  | Get single project details               |
| DELETE | `/api/projects/{id}`         | JWT  | Delete project + all its data            |
| POST   | `/api/projects/{id}/collect` | JWT  | Re-trigger data collection               |

### Data & Charts (`/api/projects/{id}/data`)

| Method | Endpoint      | Auth | Query Params                               | Description              |
| ------ | ------------- | ---- | ------------------------------------------ | ------------------------ |
| GET    | `/data/`      | JWT  | `page`, `page_size`, `platform`, `keyword` | Paginated collected data |
| GET    | `/data/stats` | JWT  | —                                          | Chart-ready statistics   |

### Chat / LLM (`/api/projects/{id}/chat`)

| Method | Endpoint               | Auth | Description                 |
| ------ | ---------------------- | ---- | --------------------------- |
| POST   | `/chat/`               | JWT  | Send message → get AI reply |
| GET    | `/chat/sessions`       | JWT  | List chat sessions          |
| GET    | `/chat/sessions/{sid}` | JWT  | Get full message history    |
| DELETE | `/chat/sessions/{sid}` | JWT  | Delete chat session         |

---

## API Usage Examples

### 1. Sign Up

```bash
curl -X POST http://localhost:8000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"username": "myuser", "password": "mypass123"}'
```

**Response:** `{ "access_token": "eyJ...", "token_type": "bearer", "user": {...} }`

### 2. Login

```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "myuser", "password": "mypass123"}'
```

### 3. Create a Project

```bash
curl -X POST http://localhost:8000/api/projects/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "AI Industry Monitor",
    "description": "Track AI industry trends",
    "keywords": ["artificial intelligence", "ChatGPT", "LLM"],
    "platforms": ["twitter", "instagram", "google"],
    "timeframe_type": "last_7_days"
  }'
```

**Timeframe options:** `last_24_hours`, `last_7_days`, `last_30_days`, `last_90_days`, `custom`

For custom timeframe add `start_date` and `end_date`:

```json
{
  "timeframe_type": "custom",
  "start_date": "2026-02-01",
  "end_date": "2026-03-01"
}
```

### 4. Check Project Status

```bash
curl http://localhost:8000/api/projects/PROJECT_ID \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

**Status flow:** `pending` → `collecting` → `completed` (or `failed`)

### 5. Get Collected Data (Paginated)

```bash
# All data (page 1, 20 per page)
curl "http://localhost:8000/api/projects/PROJECT_ID/data/?page=1&page_size=20" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"

# Filter by platform
curl "http://localhost:8000/api/projects/PROJECT_ID/data/?platform=twitter" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"

# Filter by keyword
curl "http://localhost:8000/api/projects/PROJECT_ID/data/?keyword=ChatGPT" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### 6. Get Stats for Charts

```bash
curl http://localhost:8000/api/projects/PROJECT_ID/data/stats \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

**Response includes:**

- `platform_distribution` — for Pie/Donut chart
- `daily_trend` — for Line/Area chart
- `keyword_distribution` — for Bar chart
- `engagement` — for Summary cards (total likes, comments, shares, views)
- `top_authors` — for Horizontal bar chart / Table

### 7. Chat with AI About Your Data

```bash
# Start new chat session
curl -X POST http://localhost:8000/api/projects/PROJECT_ID/chat/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{"message": "What are the main trends in the data?", "session_id": null}'

# Continue existing session
curl -X POST http://localhost:8000/api/projects/PROJECT_ID/chat/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{"message": "Tell me more about engagement", "session_id": "SESSION_ID_HERE"}'
```

---

## Docker Commands Reference

```bash
docker compose up -d          # Start PostgreSQL + pgAdmin in background
docker compose down            # Stop all containers
docker compose down -v         # Stop + DELETE all data (fresh start)
docker compose logs            # View container logs
docker compose logs db         # View only PostgreSQL logs
docker compose ps              # Check container status
docker compose restart         # Restart all containers
```

---

## Troubleshooting

| Problem                           | Solution                                                                  |
| --------------------------------- | ------------------------------------------------------------------------- |
| `docker compose up` fails         | Make sure Docker Desktop is running                                       |
| `Connection refused` on port 5432 | Run `docker ps` — check if `talkwatch_db` is running                      |
| `ModuleNotFoundError`             | Make sure virtual environment is activated: `venv\Scripts\activate`       |
| `No LLM API key configured`       | Add `GEMINI_API_KEY` or `GROQ_API_KEY` to your `.env` file                |
| Apify collection returns empty    | Check `APIFY_API_TOKEN` is valid; check free credits at console.apify.com |
| `401 Unauthorized`                | Your JWT token expired — login again to get a new token                   |
| pgAdmin can't connect to DB       | Use host `db` (not `localhost`) inside pgAdmin — Docker network name      |
| Tables not created                | Server creates tables on startup — run `python run.py` at least once      |
| Port 5432 already in use          | Stop any local PostgreSQL: `net stop postgresql-x64-16` (Windows)         |

---

## Project Structure

```
backend/
├── docker-compose.yml          # PostgreSQL + pgAdmin containers
├── requirements.txt            # Python dependencies (13 packages)
├── .env.example                # Environment variable template
├── .env                        # Your actual secrets (gitignored)
├── run.py                      # Entry point: uvicorn + optional ngrok
├── README.md                   # This file
│
└── app/
    ├── config.py               # Settings loader (reads .env)
    ├── database.py             # Async DB engine + session + init_db()
    ├── main.py                 # FastAPI app, CORS, lifespan, router includes
    │
    ├── models/                 # SQLAlchemy ORM table definitions
    │   ├── user.py             #   users table
    │   ├── project.py          #   projects table
    │   ├── collected_data.py   #   collected_data table
    │   └── chat.py             #   chat_sessions + chat_messages tables
    │
    ├── schemas/                # Pydantic v2 request/response validation
    │   ├── user.py             #   UserCreate, UserLogin, TokenResponse
    │   ├── project.py          #   ProjectCreate, ProjectResponse
    │   ├── collected_data.py   #   DataListResponse, StatsResponse
    │   └── chat.py             #   ChatSendMessage, ChatResponse
    │
    ├── routers/                # API route handlers
    │   ├── auth.py             #   POST signup, login; GET me
    │   ├── projects.py         #   CRUD + collect trigger
    │   ├── data.py             #   GET data (paginated) + stats
    │   └── chat.py             #   POST message, GET sessions/history
    │
    ├── services/               # Business logic
    │   ├── twitter_collector.py    # Apify twitter-scraper
    │   ├── instagram_collector.py  # Apify instagram-hashtag-scraper
    │   ├── google_collector.py     # Apify google-search-scraper
    │   ├── collector.py            # Orchestrator: dates + loop platforms
    │   └── llm_service.py          # Context builder + Gemini/Groq caller
    │
    └── utils/
        └── security.py         # Password hashing, JWT, get_current_user
```

---

> **Full technical documentation:** See [`docs/PROJECT_CONFIGURATION.md`](../docs/PROJECT_CONFIGURATION.md) for database schema, flowcharts, architecture diagrams, and detailed configuration reference.
