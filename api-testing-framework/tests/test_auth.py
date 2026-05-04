"""
Test Suite: Authentication & Authorization (/users, /posts)

Test Cases:
    TC-AU-01  Missing auth token → 401 on GET /users
    TC-AU-02  Invalid/expired token → 401 on GET /users
    TC-AU-03  Missing auth token → 401 on POST /users
    TC-AU-04  Missing auth token → 401 on PATCH /users/:id
    TC-AU-05  Missing auth token → 401 on DELETE /users/:id
    TC-AU-06  Valid token → 200 on GET /users
    TC-AU-07  401 response body contains error message
    TC-AU-08  Missing auth token → 401 on GET /posts (write-protected endpoint)
    TC-AU-09  Malformed token header → 401
    TC-AU-10  Auth required for POST /posts
"""

import pytest
from utils.api_client import APIClient


class TestAuthentication:
    """Tests verifying authentication and authorization behaviour."""

    def test_tc_au_01_no_token_get_users_returns_401(self, unauth_client):
        """TC-AU-01: GET /users without token should return 401."""
        response = unauth_client.get("/users")
        assert response.status_code == 401, \
            f"Expected 401 without auth, got {response.status_code}"

    def test_tc_au_02_invalid_token_returns_401(self):
        """TC-AU-02: GET /users with invalid token should return 401."""
        bad_client = APIClient(token="invalid_fake_token_12345")
        response = bad_client.get("/users")
        assert response.status_code == 401

    def test_tc_au_03_no_token_post_users_returns_401(self, unauth_client):
        """TC-AU-03: POST /users without token should return 401."""
        payload = {"name": "Ghost", "email": "ghost@test.com", "gender": "male", "status": "active"}
        response = unauth_client.post("/users", payload)
        assert response.status_code == 401

    def test_tc_au_04_no_token_patch_user_returns_401(self, unauth_client, new_user, client):
        """TC-AU-04: PATCH /users/:id without token should return 401."""
        response = unauth_client.patch(f"/users/{new_user['id']}", {"name": "Hacker"})
        assert response.status_code == 401

    def test_tc_au_05_no_token_delete_user_returns_401(self, unauth_client, new_user, client):
        """TC-AU-05: DELETE /users/:id without token should return 401."""
        response = unauth_client.delete(f"/users/{new_user['id']}")
        assert response.status_code == 401
        # Ensure user still exists (delete was blocked)
        verify = client.get(f"/users/{new_user['id']}")
        assert verify.status_code == 200, "User should still exist after blocked delete"

    def test_tc_au_06_valid_token_get_users_returns_200(self, client):
        """TC-AU-06: GET /users with valid token should return 200."""
        response = client.get("/users")
        assert response.status_code == 200

    def test_tc_au_07_401_response_contains_error_message(self, unauth_client):
        """TC-AU-07: 401 response body should include an error message."""
        response = unauth_client.get("/users")
        assert response.status_code == 401
        body = response.json()
        assert "message" in body, f"401 response should have 'message' key, got: {body}"
        assert len(body["message"]) > 0, "Error message should not be empty"

    def test_tc_au_10_no_token_post_posts_returns_401(self, unauth_client):
        """TC-AU-10: POST /posts without auth should return 401."""
        payload = {"user_id": 1, "title": "Unauthorized post", "body": "Should fail"}
        response = unauth_client.post("/posts", payload)
        assert response.status_code == 401
