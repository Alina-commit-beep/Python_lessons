import pytest

from config import BASE_URL, TOKEN
from projects_api import ProjectsApi


@pytest.fixture(scope="session")
def api():
    if not TOKEN:
        pytest.fail("Set YOUGILE_TOKEN in env or lesson_08/.env")
    return ProjectsApi(BASE_URL, TOKEN)


@pytest.fixture
def cleanup(api):
    """Собирает id созданных проектов и удаляет их после теста."""
    ids = []
    yield ids
    for project_id in ids:
        api.update(project_id, {"deleted": True})
