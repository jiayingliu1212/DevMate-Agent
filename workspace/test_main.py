import pytest
from main import app
from fastapi.testclient import TestClient

client = TestClient(app)

@pytest.mark.parametrize('path', ['/health'])
def test_health_check(path):
    response = client.get(path)
    assert response.status_code == 200
    assert response.json() == {'status': 'ok'}