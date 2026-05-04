"""
conftest.py — shared fixtures for API tests.
"""

import os
import time
import pytest
import random
from utils.api_client import APIClient


@pytest.fixture(scope="session")
def client():
    """Authenticated API client shared across all tests."""
    token = os.getenv("GOREST_TOKEN")
    if not token:
        pytest.skip("GOREST_TOKEN environment variable not set. "
                    "Register at gorest.co.in to get a free token.")
    return APIClient(token=token)


@pytest.fixture(scope="session")
def unauth_client():
    """Unauthenticated API client for auth failure tests."""
    return APIClient(token=None)


@pytest.fixture
def new_user(client):
    """
    Create a fresh user before the test and delete after.
    Yields the created user dict.
    """
    unique_id = int(time.time() * 1000) % 100000
    payload = {
        "name": f"Waqas Test User {unique_id}",
        "email": f"waqas.test.{unique_id}@example.com",
        "gender": "male",
        "status": "active"
    }
    response = client.post("/users", payload)
    assert response.status_code == 201, \
        f"Failed to create test user: {response.status_code} {response.text}"
    user = response.json()
    yield user
    # Teardown: delete user after test
    client.delete(f"/users/{user['id']}")


@pytest.fixture
def new_post(client, new_user):
    """Create a fresh post for a test user."""
    payload = {
        "user_id": new_user["id"],
        "title": "Test Post Title",
        "body": "This is the body of a test post created for QA testing."
    }
    response = client.post("/posts", payload)
    assert response.status_code == 201
    post = response.json()
    yield post
    client.delete(f"/posts/{post['id']}")
