"""
TalkWatch MVP — Database Engine & Session
Uses async SQLAlchemy with SQLite for MVP (swap to PostgreSQL later).
"""

from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase

from app.config import settings

# ── Engine ──
engine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    # SQLite needs this for async
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {},
)

# ── Session factory ──
async_session = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


# ── Base model ──
class Base(DeclarativeBase):
    pass


# ── Dependency ──
async def get_db() -> AsyncSession:
    """FastAPI dependency — yields an async DB session."""
    async with async_session() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise


# ── Create tables ──
async def init_db():
    """Create all tables (call once at startup)."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
