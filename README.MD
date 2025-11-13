# Question-Answer API

API-сервис для вопросов и ответов. Позволяет создавать вопросы, добавлять к ним ответы и управлять ими.

## Функциональные возможности

- Создание и получение вопросов
- Добавление ответов к вопросам
- Получение вопросов с ответами
- Удаление вопросов (с каскадным удалением ответов)
- Удаление отдельных ответов

## Технологии

- FastAPI
- PostgreSQL
- SQLAlchemy (асинхронный ORM)
- Docker & Docker Compose
- Alembic (миграции)

## Установка и запуск

### Требования

- Docker
- Docker Compose

### Запуск

1. Клонируйте репозиторий:
```bash
git clone git@github.com:danildobr/fast_api_Question_answer.git
```

2. Запустите приложение:
```bash
docker-compose up --build
```

3. API будет доступен по адресу: `http://localhost:8000`

## API endpoints

### Вопросы (Questions)

- `GET /questions/` — список всех вопросов
- `POST /questions/` — создать новый вопрос
- `GET /questions/{id}` — получить вопрос и все ответы на него
- `DELETE /questions/{id}` — удалить вопрос (вместе с ответами)

### Ответы (Answers)

- `POST /questions/{id}/answers/` — добавить ответ к вопросу
- `GET /answers/{id}` — получить конкретный ответ
- `DELETE /answers/{id}` — удалить ответ

## Примеры запросов

### Создание вопроса

```json
POST /questions/
{
  "text_question": "Какой самый популярный язык программирования в 2025 году?"
}
```

### Создание ответа

```json
POST /questions/1/answers/
{
  "user_id": "user_12345",
  "text_answer": "Python - это один из самых популярных языков программирования в 2025 году."
}
```

## Структура проекта

```
├── alembic/                 # Миграции
├── app_core/               # Основной код приложения
│   ├── __init__.py
│   ├── config.py           # Конфигурация
│   ├── models.py           # Модели SQLAlchemy
│   ├── schemas.py          # Pydantic схемы
│   └── dependencies.py     # Зависимости FastAPI
├── client.http             # Примеры HTTP запросов
├── server.py               # Основное приложение FastAPI
├── docker-compose.yml      # Docker Compose конфигурация
├── Dockerfile              # Docker конфигурация
├── requirements.txt        # Зависимости Python
└── README.md
```

## Переменные окружения

- `POSTGRES_DB` — имя базы данных (по умолчанию: app)
- `POSTGRES_HOST` — хост базы данных (по умолчанию: localhost)
- `POSTGRES_PORT` — порт базы данных (по умолчанию: 5431)
- `POSTGRES_USER` — пользователь базы данных (по умолчанию: app)
- `POSTGRES_PASSWORD` — пароль пользователя (по умолчанию: secret)

## Тестирование

Для тестирования API можно использовать файл `client.http` или Postman.

## Бизнес-логика

- Нельзя создать ответ к несуществующему вопросу
- Один и тот же пользователь может оставлять несколько ответов на один вопрос
- При удалении вопроса автоматически удаляются все его ответы (каскадное удаление)