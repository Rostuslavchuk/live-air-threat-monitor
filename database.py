from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from config import settings


class Base(DeclarativeBase):
    pass


engine = create_engine(
    settings.POSTGRES_CONNECTION_SYNC,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    engine,
    autoflush=False,
    expire_on_commit=False,
)
