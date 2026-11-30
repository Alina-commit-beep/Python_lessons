import uuid

from config import BASE_URL
from projects_api import ProjectsApi

FAKE_ID = "00000000-0000-0000-0000-000000000000"


def unique_title():
    return f"autotest-{uuid.uuid4()}"


# ---------- POST ----------
def test_create_project_positive(api, cleanup):
    title = unique_title()
    response = api.create({"title": title})
    assert response.status_code == 201
    project_id = response.json()["id"]
    cleanup.append(project_id)

    assert api.get(project_id).json()["title"] == title


def test_create_project_without_title_negative(api):
    response = api.create({})
    assert response.status_code == 400
    assert "title should not be empty" in response.json()["message"]


def test_create_project_invalid_token_negative():
    bad_api = ProjectsApi(BASE_URL, "invalid-token")
    response = bad_api.create({"title": unique_title()})
    assert response.status_code == 401
    assert response.json()["message"] == "Unauthorized"


# ---------- GET ----------
def test_get_project_positive(api, cleanup):
    title = unique_title()
    project_id = api.create({"title": title}).json()["id"]
    cleanup.append(project_id)

    response = api.get(project_id)
    assert response.status_code == 200
    body = response.json()
    assert body["id"] == project_id
    assert body["title"] == title


def test_get_project_not_found_negative(api):
    response = api.get(FAKE_ID)
    assert response.status_code == 404
    assert response.json()["message"] == "Проект не найден"


# ---------- PUT ----------
def test_update_project_positive(api, cleanup):
    project_id = api.create({"title": unique_title()}).json()["id"]
    cleanup.append(project_id)

    new_title = unique_title()
    response = api.update(project_id, {"title": new_title})
    assert response.status_code == 200
    assert response.json()["id"] == project_id
    assert api.get(project_id).json()["title"] == new_title


def test_update_project_not_found_negative(api):
    response = api.update(FAKE_ID, {"title": unique_title()})
    assert response.status_code == 404
    assert response.json()["message"] == "Проект не найден"
