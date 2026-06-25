import asyncio
import logging
from collections.abc import Awaitable, Callable
from typing import Any

from typing_extensions import override
from faststream import AckPolicy, BaseMiddleware, StreamMessage
from faststream.asgi import AsgiFastStream, make_ping_asgi
from faststream.rabbit import ExchangeType, RabbitBroker, RabbitExchange, RabbitQueue

from src.config import load_forvard_from_dotenv_file
from src.consumer import base_handler, dead_letter_handler
from src.db import create_session_factory

config = load_forvard_from_dotenv_file()
logging.basicConfig(level=config.LOG_LEVEL)
logger = logging.getLogger(__name__)

DLX_NAME = "dlx"
DLX_QUEUE = "test_queue.dead"
MAIN_QUEUE = "test_queue"

dlx = RabbitExchange(DLX_NAME, type=ExchangeType.DIRECT)
dead_queue = RabbitQueue(DLX_QUEUE, routing_key=DLX_QUEUE)
main_queue = RabbitQueue(
    MAIN_QUEUE,
    arguments={
        "x-dead-letter-exchange": DLX_NAME,
        "x-dead-letter-routing-key": DLX_QUEUE,
    },
)


class RetryMiddleware(BaseMiddleware):
    MAX_RETRIES: int = config.RETRY_COUNT

    @override
    async def consume_scope(
        self,
        call_next: Callable[[StreamMessage[Any]], Awaitable[Any]],
        msg: StreamMessage[Any],
    ) -> Any:
        for attempt in range(self.MAX_RETRIES + 1):
            try:
                return await call_next(msg)
            except Exception:
                if attempt == self.MAX_RETRIES:
                    logger.exception("Failed after %s retries.", self.MAX_RETRIES)
                    await msg.reject()
                    return None
                logger.exception("Attempt %s failed, retrying...", attempt + 1)
                await asyncio.sleep(2**attempt)
        return None


broker = RabbitBroker(config.rabbit_url, middlewares=[RetryMiddleware])
broker.subscriber(ack_policy=AckPolicy.MANUAL, queue=main_queue)(base_handler)
broker.subscriber(dead_queue, exchange=dlx)(dead_letter_handler)



app = AsgiFastStream(
    broker,
    asgi_routes=[
        ("/health", make_ping_asgi(broker, timeout=3.0))
    ])


@app.on_startup
async def startup() -> None:
    factory = create_session_factory(config.db_url)
    app.context.set_global("db_factory", factory)


if __name__ == "__main__":
    asyncio.run(app.run())
