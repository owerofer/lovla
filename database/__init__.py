from .engine import get_engine, get_sessionmaker
from .models import User, Homework, Goal, Progress  # если они есть

async_session = get_sessionmaker   # функция, а не готовый объект

async def init_db():
    from .base import Base
    engine = get_engine()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
