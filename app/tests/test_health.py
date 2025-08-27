import pytest
from fastapi import status

def test_health_check(client):
    """
    Test that the health check endpoint returns 200 OK and correct structure
    """
    response = client.get("/health")
    assert response.status_code == status.HTTP_200_OK
    
    data = response.json()
    assert data["status"] == "healthy"
    assert "timestamp" in data
    assert data["service"] == "nexa-api"
