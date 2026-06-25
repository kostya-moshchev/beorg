from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

from src.dto import Data
from src.models import Message


def create_session_factory(database_url: str) -> async_sessionmaker[AsyncSession]:
    engine = create_async_engine(database_url)
    return async_sessionmaker(engine, expire_on_commit=False)


async def save_db(data: Data, factory: async_sessionmaker[AsyncSession]) -> None:
    async with factory() as session:
        session.add(Message(payload=data.data))
        await session.commit()
