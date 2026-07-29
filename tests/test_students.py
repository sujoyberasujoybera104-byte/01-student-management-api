from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "success"


def test_create_student():
    response = client.post("/students", json={
        "student_id": 9001,
        "name": "Test Student",
        "age": 20,
        "branch": "CSE"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["student_id"] == 9001
    assert data["name"] == "Test Student"


def test_create_duplicate_student_fails():
    response = client.post("/students", json={
        "student_id": 9001,
        "name": "Test Student",
        "age": 20,
        "branch": "CSE"
    })
    assert response.status_code == 400


def test_get_student():
    response = client.get("/students/9001")
    assert response.status_code == 200
    assert response.json()["name"] == "Test Student"


def test_get_nonexistent_student():
    response = client.get("/students/99999")
    assert response.status_code == 404


def test_update_student():
    response = client.put("/students/9001", json={
        "name": "Updated Name",
        "age": 21,
        "branch": "AI/ML"
    })
    assert response.status_code == 200
    assert response.json()["name"] == "Updated Name"


def test_invalid_age_rejected():
    response = client.post("/students", json={
        "student_id": 9002,
        "name": "Bad Age",
        "age": -5,
        "branch": "CSE"
    })
    assert response.status_code == 422


def test_delete_student():
    response = client.delete("/students/9001")
    assert response.status_code == 200

    # confirm it's really gone
    response = client.get("/students/9001")
    assert response.status_code == 404