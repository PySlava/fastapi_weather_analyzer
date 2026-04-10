from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from src.config import settings

sync_engine = create_engine(
    url=settings.database_url_sync,
    echo=False,
)

sync_session_factory = sessionmaker(
    bind=sync_engine,
    expire_on_commit=False,
)

async_engine = create_async_engine(
    url=settings.database_url_async,
    echo=False,
)

async_session_factory = async_sessionmaker(
    bind=async_engine,
    expire_on_commit=False,
)

class Base(DeclarativeBase):
    pass
