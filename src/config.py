import os
from dotenv import load_dotenv
from dataclasses import dataclass


@dataclass(slots=True, frozen=True)
class Config:
    RABBITMQ_HOST: str
    RABBITMQ_PORT: int
    RABBITMQ_USER: str
    RABBITMQ_PASS: str
    RABBITMQ_QUEUE: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int
    POSTGRES_USER: str
    POSTGRES_PASS: str
    POSTGRES_DB: str
    POSTGRES_TABLE: str
    LOG_LEVEL: str
    RETRY_COUNT: int

    @property
    def rabbit_url(self):
        return f"amqp://{self.RABBITMQ_USER}:{self.RABBITMQ_PASS}@{self.RABBITMQ_HOST}:{self.RABBITMQ_PORT}/"

    @property
    def db_url(self):
        return f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASS}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

def load_config_from_env() -> Config:
    return Config(
        RABBITMQ_HOST=os.environ["RABBITMQ_HOST"],
        RABBITMQ_PORT=int(os.environ["RABBITMQ_PORT"]),
        RABBITMQ_USER=os.environ["RABBITMQ_USER"],
        RABBITMQ_PASS=os.environ["RABBITMQ_PASS"],
        RABBITMQ_QUEUE=os.environ["RABBITMQ_QUEUE"],
        POSTGRES_HOST=os.environ["POSTGRES_HOST"],
        POSTGRES_PORT=int(os.environ["POSTGRES_PORT"]),
        POSTGRES_USER=os.environ["POSTGRES_USER"],
        POSTGRES_PASS=os.environ["POSTGRES_PASS"],
        POSTGRES_DB=os.environ["POSTGRES_DB"],
        POSTGRES_TABLE=os.environ["POSTGRES_TABLE"],
        LOG_LEVEL=os.environ.get("LOG_LEVEL", "INFO"),
        RETRY_COUNT=int(os.environ.get("RETRY_COUNT", "3")),
    )


def load_forvard_from_dotenv_file() -> Config:
    load_dotenv()
    return load_config_from_env()
