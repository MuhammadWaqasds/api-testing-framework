"""
Test Suite: Users Endpoint (/users)
API: https://gorest.co.in/public/v2/users

Test Cases:
    TC-US-01  GET /users → 200, list of users with valid schema
    TC-US-02  GET /users/:id → 200, single user with valid schema
    TC-US-03  GET /users/:id → 404 for non-existent ID
    TC-US-04  POST /users → 201, user created successfully
    TC-US-05  POST /users → 422 for missing required fields
    TC-US-06  POST /users → 422 for invalid email format
    TC-US-07  POST /users → 422 for duplicate email
    TC-US-08  PATCH /users/:id → 200, user updated successfully
    TC-US-09  PATCH /users/:id → 404 for non-existent ID
    TC-US-10  DELETE /users/:id → 204 on success
    TC-US-11  DELETE /users/:id → 404 for non-existent ID
    TC-US-12  GET /users?page=1 → pagination works correctly
    TC-US-13  GET /users?name= → filter by name parameter
    TC-US-14  GET /users?status=active → filter by status
    TC-US-15  POST /users → 422 for invalid gender value
"""

import time
import pytest
from utils.schema_validator import validate_user_schema, validate_list_response


class TestUsersEndpoint:
    """CRUD tests for the /users endpoint."""

    def test_tc_us_01_get_users_returns_200_and_valid_schema(self, client):
        """TC-US-01: GET /users should return 200 with a list of valid user objects."""
        response = client.get("/users")
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        validate_list_response(response.json(), validate_user_schema)

    def test_tc_us_02_get_user_by_id_returns_valid_schema(self, client, new_user):
        """TC-US-02: GET /users/:id should return 200 with valid user schema."""
        response = client.get(f"/users/{new_user['id']}")
        assert response.status_code == 200
        validate_user_schema(response.json())

    def test_tc_us_03_get_nonexistent_user_returns_404(self, client):
        """TC-US-03: GET /users/:id with invalid ID should return 404."""
        response = client.get("/users/9999999999")
        assert response.status_code == 404, f"Expected 404, got {response.status_code}"

    def test_tc_us_04_create_user_returns_201(self, client):
        """TC-US-04: POST /users with valid data should return 201."""
        uid = int(time.time() * 1000) % 100000
        payload = {
            "name": f"TC04 Test User {uid}",
            "email": f"tc04.{uid}@qatest.com",
            "gender": "female",
            "status": "active"
        }
        response = client.post("/users", payload)
        assert response.status_code == 201, f"Expected 201, got {response.status_code}\n{response.text}"
        created = response.json()
        validate_user_schema(created)
        assert created["email"] == payload["email"]
        # Cleanup
        client.delete(f"/users/{created['id']}")

    @pytest.mark.parametrize("missing_field", ["name", "email", "gender", "status"])
    def test_tc_us_05_create_user_missing_required_field_returns_422(self, client, missing_field):
        """TC-US-05: POST /users with missing required fields should return 422."""
        uid = int(time.time() * 1000) % 100000
        payload = {
            "name": f"Missing Field {uid}",
            "email": f"missing.{uid}@qatest.com",
            "gender": "male",
            "status": "active"
        }
        del payload[missing_field]
        response = client.post("/users", payload)
        assert response.status_code == 422, \
            f"Expected 422 when '{missing_field}' is missing, got {response.status_code}"

    def test_tc_us_06_create_user_invalid_email_returns_422(self, client):
        """TC-US-06: POST /users with invalid email should return 422."""
        payload = {"name": "Invalid Email", "email": "not-an-email", "gender": "male", "status": "active"}
        response = client.post("/users", payload)
        assert response.status_code == 422

    def test_tc_us_07_create_user_duplicate_email_returns_422(self, client, new_user):
        """TC-US-07: POST /users with an existing email should return 422."""
        payload = {
            "name": "Duplicate Email User",
            "email": new_user["email"],  # already exists
            "gender": "female",
            "status": "active"
        }
        response = client.post("/users", payload)
        assert response.status_code == 422, \
            f"Expected 422 for duplicate email, got {response.status_code}"

    def test_tc_us_08_update_user_returns_200(self, client, new_user):
        """TC-US-08: PATCH /users/:id with valid data should return 200."""
        payload = {"name": "Updated Name by QA Test"}
        response = client.patch(f"/users/{new_user['id']}", payload)
        assert response.status_code == 200
        assert response.json()["name"] == payload["name"]

    def test_tc_us_09_update_nonexistent_user_returns_404(self, client):
        """TC-US-09: PATCH /users/:id on non-existent ID should return 404."""
        response = client.patch("/users/9999999999", {"name": "Ghost"})
        assert response.status_code == 404

    def test_tc_us_10_delete_user_returns_204(self, client):
        """TC-US-10: DELETE /users/:id on valid user should return 204."""
        uid = int(time.time() * 1000) % 100000
        create_resp = client.post("/users", {
            "name": f"To Delete {uid}", "email": f"delete.{uid}@qa.com",
            "gender": "male", "status": "active"
        })
        assert create_resp.status_code == 201
        user_id = create_resp.json()["id"]
        delete_resp = client.delete(f"/users/{user_id}")
        assert delete_resp.status_code == 204, \
            f"Expected 204 on delete, got {delete_resp.status_code}"

    def test_tc_us_11_delete_nonexistent_user_returns_404(self, client):
        """TC-US-11: DELETE /users/:id on non-existent ID should return 404."""
        response = client.delete("/users/9999999999")
        assert response.status_code == 404

    def test_tc_us_12_pagination_page_1_returns_results(self, client):
        """TC-US-12: GET /users?page=1 should return results."""
        response = client.get("/users", params={"page": 1})
        assert response.status_code == 200
        assert len(response.json()) > 0, "Page 1 should contain at least one user"

    def test_tc_us_14_filter_by_active_status(self, client):
        """TC-US-14: GET /users?status=active should return only active users."""
        response = client.get("/users", params={"status": "active"})
        assert response.status_code == 200
        for user in response.json():
            assert user["status"] == "active", \
                f"Expected status='active', got '{user['status']}'"

    def test_tc_us_15_invalid_gender_returns_422(self, client):
        """TC-US-15: POST /users with invalid gender should return 422."""
        uid = int(time.time() * 1000) % 100000
        payload = {
            "name": f"Bad Gender {uid}", "email": f"badgender.{uid}@qa.com",
            "gender": "attack_helicopter",  # invalid
            "status": "active"
        }
        response = client.post("/users", payload)
        assert response.status_code == 422
