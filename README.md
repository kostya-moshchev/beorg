# app

Сервис читает сообщения из очереди RabbitMQ и сохраняет их в PostgreSQL. При ошибке обработки выполняются повторные попытки с exponential backoff, после чего сообщение уходит в DLQ

## Зависимости

- Python 3.12+
- RabbitMQ
- PostgreSQL

## Запуск

Поднять инфраструктуру и применить миграции:

```bash
docker compose up -d postgres rabbitmq migrations
```

Запустить приложение:

```bash
python main.py
```

## Конфигурация

Скопируй `.env.example` в `.env` и заполни переменные.

## Health check

```
GET /health
```
