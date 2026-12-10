"""Async engine, sessions, and table creation for learning"""

from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker, create_async_engine

from app.core.config import get_settings

_engine = AsyncEngine | None = None
_SessionLocal: async_sessionmaker[AsyncSession] | None = None

def init_engine(database_url: str | None = None) -> AsyncEngine:
    global _engine, _SessionLocal
    url = database_url or get_settings().databse.url
    _engine = create_async_engine(url, pool_size=5, max_overflow=5, pool_pre_ping=True)
    _SessionLocal = async_sessionmaker(_engine, class_=AsyncSession, expire_on_commit=False)
    return _engine

def get_session_factory() -> async_sessionmaker[AsyncSession]:
    if _SessionLocal is None:
        init_engine()
    assert _SessionLocal is not None
    return _SessionLocal

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    factory = get_session_factory()
    async with factory() as session:
        try:
            yield session
        except Exception:
            await session.rollback()
            raise


async def init_db() -> None:
    from app.db.base import Base
    from app.db.models import movie as _movie
    from app.db.models import user as _user 

    engine = _engine or init_engine()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    