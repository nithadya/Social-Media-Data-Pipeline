"""
TalkWatch MVP — FastAPI Application Entry Point
"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import init_db
from app.routers import auth, projects, data

# ── Logging ──
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


# ── Lifespan (startup/shutdown) ──
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create DB tables on startup."""
    logger.info("Starting TalkWatch MVP...")
    await init_db()
    logger.info("Database tables created / verified.")
    yield
    logger.info("Shutting down TalkWatch MVP.")


# ── FastAPI app ──
app = FastAPI(
    title=settings.APP_NAME,
    description=(
        "TalkWatch MVP — Social media monitoring platform.\n\n"
        "Collects data from Twitter/X, Instagram, and Facebook based on "
        "user-defined keywords and timeframes."
    ),
    version="0.1.0",
    lifespan=lifespan,
    docs_url="/docs",       # Swagger UI
    redoc_url="/redoc",     # ReDoc
)

# ── CORS (allow frontend to call API) ──
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For MVP — restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Register routers ──
app.include_router(auth.router)
app.include_router(projects.router)
app.include_router(data.router)


# ── Root endpoint ──
@app.get("/", tags=["Health"])
async def root():
    return {
        "app": settings.APP_NAME,
        "version": "0.1.0",
        "status": "running",
        "docs": "/docs",
    }


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "healthy"}
