from fastapi.testclient import TestClient
from app.main import app, tasks

client = TestClient(app)


def setup_function():
    tasks.clear()


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_complete_task():
    created = client.post(
        "/tasks",
        json={"title": "Learn Codex", "description": "Ship a first change"},
    )
    assert created.status_code == 201
    task = created.json()
    assert task["completed"] is False

    completed = client.patch(f"/tasks/{task['id']}/complete")
    assert completed.status_code == 200
    assert completed.json()["completed"] is True


def test_get_task_by_id():
    created = client.post(
        "/tasks",
        json={"title": "Find this task", "description": "Lookup by ID"},
    )
    task = created.json()

    response = client.get(f"/tasks/{task['id']}")

    assert response.status_code == 200
    assert response.json() == task


def test_get_missing_task_returns_404():
    response = client.get("/tasks/not-a-real-id")

    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


def test_completing_missing_task_returns_404():
    response = client.patch("/tasks/not-a-real-id/complete")
    assert response.status_code == 404
