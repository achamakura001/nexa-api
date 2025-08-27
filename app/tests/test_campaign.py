import pytest
from fastapi import status
from uuid import UUID

def test_create_campaign(client):
    """
    Test creating a campaign with valid data
    """
    campaign_data = {
        "domain": "test.com",
        "audience_model": "test_model",
        "email_address": "test@example.com",
        "description": "Test campaign"
    }
    
    response = client.post("/campaigns/", json=campaign_data)
    assert response.status_code == status.HTTP_201_CREATED
    
    data = response.json()
    assert isinstance(data["campaign_id"], str)
    # Verify it's a valid UUID
    UUID(data["campaign_id"])
    assert data["domain"] == campaign_data["domain"]
    assert data["audience_model"] == campaign_data["audience_model"]
    assert data["email_address"] == campaign_data["email_address"]
    assert data["description"] == campaign_data["description"]

def test_create_campaign_invalid_email(client):
    """
    Test creating a campaign with invalid email
    """
    campaign_data = {
        "domain": "test.com",
        "audience_model": "test_model",
        "email_address": "invalid_email",
        "description": "Test campaign"
    }
    
    response = client.post("/campaigns/", json=campaign_data)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

def test_create_campaign_xss_attempt(client):
    """
    Test creating a campaign with XSS attempt
    """
    campaign_data = {
        "domain": "<script>alert('xss')</script>",
        "audience_model": "test_model",
        "email_address": "test@example.com",
        "description": "Test campaign"
    }
    
    response = client.post("/campaigns/", json=campaign_data)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY
