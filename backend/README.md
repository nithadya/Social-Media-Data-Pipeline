# TalkWatch Backend

Social media monitoring & analytics API built with FastAPI + PostgreSQL.

## Tech Stack

- **FastAPI** — async Python web framework
- **PostgreSQL 16** — database (via Docker)
- **SQLAlchemy 2.0 async** — ORM with asyncpg driver
- **Apify** — data collection from Twitter, Instagram, Google
- **Gemini / Groq** — LLM chat with collected data
- **ngrok** — expose local server for frontend dev

## Quick Setup

### 1. Start PostgreSQL

```bash
docker compose up -d
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment

```bash
copy .env.example .env
# Edit .env with your API keys
```

Required keys:

- `APIFY_API_TOKEN` — get from https://console.apify.com/account/integrations
- `GEMINI_API_KEY` or `GROQ_API_KEY` — at least one LLM key

### 5. Run the server

```bash
python run.py
```

Server starts at **http://localhost:8000**
API docs at **http://localhost:8000/docs**

### 6. Expose via ngrok (optional)

Set in `.env`:

```
USE_NGROK=true
NGROK_AUTH_TOKEN=your_ngrok_token
```

Then run `python run.py` — the public URL will be printed in the console.

---

## API Endpoints

### Auth

| Method | Endpoint           | Description       |
| ------ | ------------------ | ----------------- |
| POST   | `/api/auth/signup` | Create account    |
| POST   | `/api/auth/login`  | Login & get token |
| GET    | `/api/auth/me`     | Get current user  |

### Projects

| Method | Endpoint                     | Description                          |
| ------ | ---------------------------- | ------------------------------------ |
| POST   | `/api/projects/`             | Create project (triggers collection) |
| GET    | `/api/projects/`             | List user's projects                 |
| GET    | `/api/projects/{id}`         | Get project details                  |
| DELETE | `/api/projects/{id}`         | Delete project                       |
| POST   | `/api/projects/{id}/collect` | Re-trigger data collection           |

### Data & Charts

| Method | Endpoint                        | Description              |
| ------ | ------------------------------- | ------------------------ |
| GET    | `/api/projects/{id}/data/`      | Paginated collected data |
| GET    | `/api/projects/{id}/data/stats` | Chart-ready statistics   |

### Chat (LLM)

| Method | Endpoint                                 | Description         |
| ------ | ---------------------------------------- | ------------------- |
| POST   | `/api/projects/{id}/chat/`               | Send message to LLM |
| GET    | `/api/projects/{id}/chat/sessions`       | List chat sessions  |
| GET    | `/api/projects/{id}/chat/sessions/{sid}` | Get chat history    |
| DELETE | `/api/projects/{id}/chat/sessions/{sid}` | Delete session      |

---

## Example: Create Project

```json
POST /api/projects/
Authorization: Bearer <token>

{
  "name": "AI Industry Monitor",
  "description": "Track AI industry trends",
  "keywords": ["artificial intelligence", "ChatGPT", "LLM"],
  "platforms": ["twitter", "instagram", "google"],
  "timeframe_type": "last_7_days"
}
```

Timeframe options: `last_24_hours`, `last_7_days`, `last_30_days`, `last_90_days`, `custom`

For custom timeframe:

```json
{
  "timeframe_type": "custom",
  "start_date": "2026-02-01",
  "end_date": "2026-03-01"
}
```
