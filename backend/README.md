# TalkWatch MVP — Backend

Social media monitoring platform MVP built with **FastAPI** + **Python**.

## Quick Start

### 1. Create virtual environment

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment

```bash
cp .env.example .env
# Edit .env and add your API keys
```

### 4. Run the server

```bash
uvicorn app.main:app --reload --port 8000
```

### 5. Open API docs

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## Project Structure

```
backend/
├── app/
│   ├── main.py                  # FastAPI entry point
│   ├── config.py                # Settings from .env
│   ├── database.py              # Async SQLAlchemy setup
│   ├── models/
│   │   ├── user.py              # User model
│   │   ├── project.py           # Project model (keywords, timeframe, platforms)
│   │   └── collected_data.py    # Unified social media post model
│   ├── schemas/
│   │   ├── user.py              # Auth request/response schemas
│   │   ├── project.py           # Project CRUD schemas
│   │   └── collected_data.py    # Data response schemas
│   ├── routers/
│   │   ├── auth.py              # POST /api/auth/signup, /login, GET /me
│   │   ├── projects.py          # CRUD /api/projects
│   │   └── data.py              # GET /api/projects/{id}/data
│   ├── services/
│   │   ├── twitter_collector.py    # Twitter/X API v2 via tweepy
│   │   ├── instagram_collector.py  # Instagram via Apify
│   │   ├── facebook_collector.py   # Facebook via Apify
│   │   └── data_collector.py       # Orchestrator (background task)
│   └── utils/
│       └── security.py          # Password hashing, JWT tokens
├── requirements.txt
├── .env.example
└── README.md
```

---

## API Endpoints

### Authentication

| Method | Endpoint           | Description              |
| ------ | ------------------ | ------------------------ |
| POST   | `/api/auth/signup` | Register new user        |
| POST   | `/api/auth/login`  | Login, get JWT token     |
| GET    | `/api/auth/me`     | Get current user profile |

### Projects

| Method | Endpoint             | Description                               |
| ------ | -------------------- | ----------------------------------------- |
| POST   | `/api/projects`      | Create project (triggers data collection) |
| GET    | `/api/projects`      | List all user's projects                  |
| GET    | `/api/projects/{id}` | Get single project                        |
| PUT    | `/api/projects/{id}` | Update project                            |
| DELETE | `/api/projects/{id}` | Delete project + data                     |

### Collected Data

| Method | Endpoint                            | Description                                 |
| ------ | ----------------------------------- | ------------------------------------------- |
| GET    | `/api/projects/{id}/data`           | Get collected posts (paginated, filterable) |
| GET    | `/api/projects/{id}/data/status`    | Collection status + counts                  |
| POST   | `/api/projects/{id}/data/recollect` | Trigger re-collection                       |

---

## API Keys Required

| Service                          | Where to Get                                   | Cost                |
| -------------------------------- | ---------------------------------------------- | ------------------- |
| **Twitter/X API**                | https://developer.x.com/en/portal/dashboard    | Basic: $100/mo      |
| **Apify** (Instagram + Facebook) | https://console.apify.com/account/integrations | Free: $5/mo credits |

---

## How Data Collection Works

1. User creates a project with keywords, timeframe, and platforms
2. A **background task** starts automatically
3. For each selected platform:
   - **Twitter**: Searches tweets via official API v2 (`tweepy`)
   - **Instagram**: Scrapes hashtag posts via Apify actor
   - **Facebook**: Scrapes public posts via Apify actor
4. Results are **normalized** into a unified schema
5. **Deduplicated** against existing data
6. Stored in the database
7. Project status updated to "completed"

---

## Example: Create a Project (cURL)

```bash
# 1. Signup
curl -X POST http://localhost:8000/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "username": "testuser", "password": "secret123"}'

# 2. Create project (use the token from signup response)
curl -X POST http://localhost:8000/api/projects \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{
    "name": "Brand Monitor",
    "description": "Track brand mentions",
    "keywords": ["fastapi", "python", "webdev"],
    "start_date": "2026-03-01T00:00:00Z",
    "end_date": "2026-03-06T00:00:00Z",
    "platforms": ["twitter", "instagram"]
  }'

# 3. Check collection status
curl http://localhost:8000/api/projects/PROJECT_ID/data/status \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"

# 4. Get collected data
curl "http://localhost:8000/api/projects/PROJECT_ID/data?platform=twitter&limit=10" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```
