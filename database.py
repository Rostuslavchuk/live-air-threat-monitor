from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from config import settings


class Base(DeclarativeBase):
    pass


engine = create_engine(
    settings.POSTGRES_CONNECTION_SYNC,
    pool_pre_ping=True,
)
SessionLocal = sessionmaker(
    engine, autoflush=False, expire_on_commit=False, autocommit=False
)


async_engine = create_async_engine(
    settings.POSTGRES_CONNECTION_ASYNC, pool_pre_ping=True
)
AsyncSesssionLocal = async_sessionmaker(
    async_engine, autoflush=False, expire_on_commit=False, autocommit=False
)


async def get_db():
    async with AsyncSesssionLocal() as session:
        yield session


async def close_db():
    await async_engine.dispose()
