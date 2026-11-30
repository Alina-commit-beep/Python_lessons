import random

import pytest
from sqlalchemy import create_engine, delete
from sqlalchemy.orm import Session

from config import DB_URL
from models import Subject


@pytest.fixture(scope="session")
def engine():
    if not DB_URL:
        pytest.fail("Set DB_URL in env or lesson_09/.env")
    engine = create_engine(DB_URL)
    yield engine
    engine.dispose()


@pytest.fixture
def session(engine):
    with Session(engine) as session:
        yield session


@pytest.fixture
def subject_id(engine):
    """Уникальный id (в базе уже есть 1-16) и очистка после теста."""
    new_id = random.randint(100000, 999999)
    yield new_id
    with Session(engine) as cleanup_session:
        cleanup_session.execute(
            delete(Subject).where(Subject.subject_id == new_id)
        )
        cleanup_session.commit()
