from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from config import settings

engine = None
async_session = None

def get_engine():
    global engine
    if engine is None:
        if not settings.database_url or settings.database_url.strip() == "":
            raise RuntimeError("DATABASE_URL не задан")
        engine = create_async_engine(
            settings.database_url,
            echo=False,
            pool_pre_ping=True,
        )
    return engine


def get_sessionmaker():
    global async_session
    if async_session is None:
        async_session = async_sessionmaker(
            get_engine(),
            class_=AsyncSession,
            expire_on_commit=False,
        )
    return async_session
