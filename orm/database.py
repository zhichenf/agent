from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from typing import AsyncGenerator

DATABASE_URL = "sqlite+aiosqlite:///./books.db"

engine = create_async_engine(
    DATABASE_URL,
    echo = True,
    future = True
)

async_session = async_sessionmaker(
    engine,
    class_ = AsyncSession,
    expire_on_commit=False
)

# 获取session
async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session() as session:
        yield session