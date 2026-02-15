import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.core.db import engine as _engine


@pytest.fixture()
def client():
    """HTTP-клиент для вызова FastAPI."""
    return TestClient(app)


@pytest.fixture()
def engine():
    """SQLAlchemy engine для прямых SQL-запросов в тестах."""
    return _engine


@pytest.fixture(autouse=True)
def clean_db():
    """
    Автоматическая очистка базы данных перед каждым тестом.

    С целью:
    - чтобы тесты не зависели друг от друга
    - чтобы id начинались с 1
    - чтобы данные после прошлых тестов не ломали следующие
    """
    with _engine.begin() as conn:
        conn.exec_driver_sql(
            "TRUNCATE TABLE chats, messages RESTART IDENTITY CASCADE;")
