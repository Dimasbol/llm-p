# llm-p

## Описание проекта

`llm-p` — это серверное приложение на FastAPI, предоставляющее защищённый API для работы с большой языковой моделью через OpenRouter.

В проекте реализованы:

- регистрация и вход пользователя;
- аутентификация и авторизация через JWT;
- хранение пользователей и истории диалога в SQLite;
- интеграция с LLM через OpenRouter;
- разделение ответственности между слоями приложения:
  `API -> UseCases -> Repositories -> DB / Services`.

Проект выполнен в рамках лабораторной/практической работы по теме построения защищённого API для работы с большой языковой моделью.

---

## Цель работы

Цель работы — разработать backend-приложение на FastAPI, которое:

- предоставляет защищённые HTTP-эндпоинты;
- использует JWT для аутентификации;
- хранит данные пользователей и историю диалогов в SQLite;
- работает с внешним LLM API через OpenRouter;
- соблюдает слоистую архитектуру приложения.

---

## Используемый стек

- Python 3.11+
- FastAPI
- Uvicorn
- SQLAlchemy 2.0
- SQLite
- Pydantic / pydantic-settings
- python-jose
- passlib + bcrypt
- httpx
- uv
- Ruff

---

## Архитектура проекта

Проект построен по принципу разделения ответственности:

- **API layer** — HTTP-слой, принимает запросы и возвращает ответы;
- **UseCases layer** — бизнес-логика приложения;
- **Repositories layer** — доступ к данным через SQLAlchemy;
- **Services layer** — интеграция с внешним сервисом OpenRouter;
- **DB layer** — модели и инфраструктура подключения к базе;
- **Core layer** — конфигурация, безопасность, доменные ошибки.

---

## Скриншоты работы эндпоинтов

### 1. Регистрация пользователя — `POST /auth/register`

![Регистрация пользователя](docs/screenshots/01-register.png)

### 2. Логин и получение JWT — `POST /auth/login`

![Логин и получение JWT](docs/screenshots/02-login.png)

### 3. Авторизация в Swagger

![Авторизация в Swagger](docs/screenshots/03-authorize.png)

### 4. Запрос к LLM — `POST /chat`

![Запрос к LLM](docs/screenshots/04-chat-post.png)

### 5. Получение истории — `GET /chat/history`

![История диалога](docs/screenshots/05-chat-history-get.png)

### 6. Очистка истории — `DELETE /chat/history`

![Очистка истории](docs/screenshots/06-chat-history-delete.png)

## Структура проекта

```text
llm-p/
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── security.py
│   │   └── errors.py
│   │
│   ├── db/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── session.py
│   │   └── models.py
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── user.py
│   │   └── chat.py
│   │
│   ├── repositories/
│   │   ├── __init__.py
│   │   ├── users.py
│   │   └── chat_messages.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── openrouter_client.py
│   │
│   ├── usecases/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   └── chat.py
│   │
│   └── api/
│       ├── __init__.py
│       ├── deps.py
│       ├── routes_auth.py
│       └── routes_chat.py
│
├── docs/
│   └── screenshots/
│       ├── 01-register.png
│       ├── 02-login.png
│       ├── 03-authorize.png
│       ├── 04-chat-post.png
│       ├── 05-chat-history-get.png
│       └── 06-chat-history-delete.png
│
├── .env.example
├── .gitignore
├── README.md
├── pyproject.toml
├── requirements.txt
└── uv.lock