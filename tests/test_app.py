
import pytest
import app as college_app


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(
        college_app,
        "users",
        [
            {"id": 1, "name": "Ali", "major": "Software"},
            {"id": 2, "name": "Sara", "major": "IT"}
        ]
    )

    monkeypatch.setattr(
        college_app,
        "tasks",
        [
            {"id": 1, "title": "Programming Assignment", "completed": False}
        ]
    )

    college_app.app.config.update(TESTING=True)

    with college_app.app.test_client() as test_client:
        yield test_client


def test_get_users(client):
    response = client.get("/api/users")
    assert response.status_code == 200


def test_get_existing_user(client):
    response = client.get("/api/users/1")
    assert response.status_code == 200


def test_get_nonexistent_user(client):
    response = client.get("/api/users/999")
    assert response.status_code == 404


def test_create_user(client):
    response = client.post(
        "/api/users",
        json={"name": "Reza", "major": "IT"}
    )
    assert response.status_code == 201


def test_create_user_without_name(client):
    response = client.post(
        "/api/users",
        json={"major": "IT"}
    )
    assert response.status_code == 400
