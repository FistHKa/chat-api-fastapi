# 💬 Chat API (FastAPI + PostgreSQL)

## 🧩 Overview

Chat API is a REST backend service that implements a minimal messaging system.

The service allows clients to:
- create chats  
- send messages  
- retrieve recent chat history  
- automatically remove related data on deletion

The project simulates a real production backend and demonstrates how a web service:
- accepts HTTP requests
- validates input data
- interacts with a relational database
- applies business logic
- returns structured JSON responses

The application is fully containerized and can be launched with a single command.
It focuses on predictable behavior, clean architecture and reproducible environment setup.

### Stack (short)

FastAPI • PostgreSQL • SQLAlchemy 2.0 • Alembic • Docker • Pytest

---

## 🎯 Project Goal

The goal of this project is to design and implement a small production-style backend service that manages chats and messages.

The service demonstrates how a typical web backend works:

- accept HTTP requests  
- validate input data  
- interact with a relational database  
- apply business logic  
- return structured JSON responses  
- log actions  
- be fully reproducible via Docker  
- be covered by automated tests

The API allows clients to create chats, send messages, retrieve chats with recent messages, and delete chats together with all related data.

The project focuses on clean architecture, predictable behavior and separation of responsibilities between layers.

---

## ⚙️ Functionality

- **POST /chats/** — create a chat (title length 1..200, whitespace trimmed)
- **POST /chats/{chat_id}/messages/** — send a message to a chat (text length 1..5000)
- **GET /chats/{chat_id}?limit=20** — get a chat and the last N messages (default 20, maximum 100)
- **DELETE /chats/{chat_id}** — delete a chat together with all its messages

Messages are returned ordered by creation time.

---

## 🚀 Quick Start

### 1) Clone repository

```bash
git clone https://github.com/FistHKa/chat-api-fastapi.git
cd chat-api-fastapi
```

### 2) Create environment file

```bash
cp .env.example .env
```

### 3) Run services

```bash
docker compose up --build
```

### 4) After startup the API is available at:

```bash
Swagger UI: http://localhost:8000/docs
OpenAPI JSON: http://localhost:8000/openapi.json
```

Health check:

```bash
GET http://localhost:8000/health
```

Response:

```json
{"status": "ok"}
```

Stop:

```bash
docker compose down
```

---

## 🧪 Run Tests Quickly

```bash
docker compose exec api pytest -q
```

The tests run against a real PostgreSQL database and verify API behavior instead of mocking database calls.

---

## 🛠️ Technology Stack

- Python 3.11
- FastAPI — HTTP framework and routing
- Pydantic — request validation and response serialization
- PostgreSQL 16 — relational database  
- SQLAlchemy 2.x — ORM mapping Python objects to database tables  
- Alembic — database schema migrations  
- Docker & Docker Compose — reproducible environment  
- Pytest — automated testing  
- Uvicorn — ASGI web server  
- Logging — request and application event logging

---

## 🏗️ Architecture

The service follows a layered architecture:

API layer (FastAPI routers)
→ validation layer (Pydantic schemas)
→ business logic (repositories)
→ persistence layer (SQLAlchemy ORM)
→ PostgreSQL database

Alembic is used for versioned schema migrations.

This separation keeps HTTP handling independent from database operations and makes the code testable.

---

## 📁 Project Structure

The project is organized as a Python package and divided into layers: API (routes), business logic (repositories), 
database models (models), response schemas (schemas), configuration and dependencies (core), and tests (tests).

```text
├── app/
│ ├── main.py
│ ├── api/
│ │ └── routes/
│ │ └── chats.py
│ ├── core/
│ │ ├── config.py
│ │ ├── db.py
│ │ ├── deps.py
│ │ └── logging.py
│ ├── models/
│ │ ├── chat.py
│ │ └── message.py
│ ├── repositories/
│ │ ├── chats.py
│ │ └── messages.py
│ └── schemas/
│ ├── chats.py
│ └── messages.py
├── alembic/
│ └── versions/
├── tests/
│ ├── conftest.py
│ └── test_chat_api.py
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
├── alembic.ini
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🧠 Design Decisions

**Repository Layer**
Database operations are placed in repositories instead of routes.  
This keeps HTTP logic separated from storage logic and makes the code easier to maintain and test.

**Database Cascade Delete**
Messages are deleted automatically by PostgreSQL using a foreign key with ON DELETE CASCADE.  
This guarantees data integrity and avoids manual deletion loops in Python.

**Response Models**
FastAPI response_model is used to strictly control the output format and avoid returning internal ORM fields.

**Limit Restriction** 
The messages endpoint has a maximum limit (100) to prevent heavy database queries and uncontrolled memory usage.

**PostgreSQL instead of SQLite** 
PostgreSQL supports transactions, concurrency and real multi-user behavior.  
SQLite is single-writer and unsuitable for real services.

**Indexes**
An index on (chat_id, created_at) is added to efficiently fetch the latest messages.  
The “last N messages in a chat” query runs in logarithmic time instead of full table scan.

---

## 🗄️ Database Migrations (Alembic)

### Apply migrations (create tables)

```bash
docker compose exec api alembic upgrade head
```

### Create migration

```bash
docker compose exec api alembic revision --autogenerate -m "message"
```

### Rollback one step

```bash
docker compose exec api alembic downgrade -1
```

On the first run database migrations are applied automatically.

---

## 🔍 Testing Strategy (pytest)

The project uses integration-level API tests.
Tests run against a real PostgreSQL database inside Docker.
Before each test the database is cleaned, so this guarantees:

- independent tests  
- deterministic results  
- no state leakage between tests

No database mocking is used.

Run tests:

```bash
docker compose exec api pytest -vv
```

---

## 📜 Logging

The application writes logs for:

- chat creation  
- message creation  
- chat deletion  
- 404 access attempts

Logs can be viewed with:

```bash
docker compose logs -f api
```

Database logs:

```bash
docker compose logs -f db
```

This allows tracing user actions and debugging issues.

---

## 💼 What This Project Demonstrates

- REST API design
- layered backend architecture
- ORM usage
- database migrations
- containerized deployment
- structured logging
- automated testing
- safe database usage
- handling relational data

---

## 📝 Notes

- Input validation is performed via Pydantic schemas.  
- All timestamps are stored as timezone-aware values.  
- Deleting a chat removes all messages atomically at the database level.  
- The service can be fully launched with a single command and tested automatically.