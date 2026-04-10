from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_create_task():
    response = client.post(
        url="/weather/analyze",
        json={"city": "Kyiv"},
    )
    assert response.status_code == 200
    data = response.json()
    assert "task_id" in data
    assert isinstance(data["task_id"], str)


def test_get_result():
    task_id = "123"
    response = client.get(f"/weather/result/{task_id}")
    assert response.status_code == 200
    data = response.json()
    assert "status" in data
