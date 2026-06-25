FROM python:3.12-slim

WORKDIR /app

RUN pip install uv

COPY pyproject.toml ./
RUN uv pip install --system \
    "faststream[rabbit]>=0.7.1" \
    "sqlalchemy>=2.0.51" \
    asyncpg \
    alembic \
    python-dotenv

COPY . .

ENV PYTHONPATH=/app

CMD ["python", "main.py"]
