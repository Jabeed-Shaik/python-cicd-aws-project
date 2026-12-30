
import pytest
from app import app


# Create a test client for our Flask application
@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


# Test 1: Homepage
def test_homepage(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Welcome to DevOps Deployment Monitor"


# Test 2: Health endpoint
def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


# Test 3: Users API
def test_users(client):
    response = client.get("/api/users")

    assert response.status_code == 200

    users = response.get_json()

    assert len(users) == 3
    assert users[0]["name"] == "John"


# Test 4: Application status
def test_status(client):
    response = client.get("/api/status")

    assert response.status_code == 200

    data = response.get_json()

    assert data["application"] == "DevOps Deployment Monitor"
    assert data["status"] == "running"
    assert "version" in data
    assert "environment" in data
	
# Test 5: Application information
def test_info(client):
    response = client.get("/api/info")

    assert response.status_code == 200

    data = response.get_json()

    assert data["application"] == "DevOps Deployment Monitor"
    assert "version" in data
    assert "environment" in data
