import logging
from typing import Annotated, TypeAlias

from faststream import Context
from faststream.rabbit.annotations import RabbitMessage
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from src.db import save_db
from src.dto import Data

logger = logging.getLogger(__name__)

FactoryDep: TypeAlias = Annotated[async_sessionmaker[AsyncSession], Context("db_factory")]


async def base_handler(data: Data, msg: RabbitMessage, factory: FactoryDep) -> None:
    await save_db(data, factory)
    await msg.ack()


async def dead_letter_handler(msg: RabbitMessage) -> None:
    logger.error("Dead letter received: %s", await msg.decode())