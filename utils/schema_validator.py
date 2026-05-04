"""
schema_validator.py — JSON schema validation helpers for API response bodies.
"""


def validate_user_schema(user: dict):
    """Assert all required fields are present and correctly typed in a user object."""
    required_fields = {
        "id": int,
        "name": str,
        "email": str,
        "gender": str,
        "status": str,
    }
    for field, expected_type in required_fields.items():
        assert field in user, f"Missing field '{field}' in user response"
        assert isinstance(user[field], expected_type), \
            f"Field '{field}' expected {expected_type.__name__}, got {type(user[field]).__name__}"

    assert user["gender"] in ("male", "female"), \
        f"'gender' must be 'male' or 'female', got '{user['gender']}'"
    assert user["status"] in ("active", "inactive"), \
        f"'status' must be 'active' or 'inactive', got '{user['status']}'"


def validate_post_schema(post: dict):
    """Assert all required fields present in a post object."""
    required_fields = {"id": int, "user_id": int, "title": str, "body": str}
    for field, expected_type in required_fields.items():
        assert field in post, f"Missing field '{field}' in post response"
        assert isinstance(post[field], expected_type), \
            f"Field '{field}' expected {expected_type.__name__}, got {type(post[field]).__name__}"


def validate_list_response(response_json, item_validator):
    """Assert a list response is a non-empty list with valid items."""
    assert isinstance(response_json, list), \
        f"Expected list response, got {type(response_json).__name__}"
    assert len(response_json) > 0, "Expected at least one item in list response"
    for item in response_json:
        item_validator(item)


def assert_error_schema(response_json):
    """Assert error response contains a 'message' or 'field'+'message' pair."""
    if isinstance(response_json, list):
        for error in response_json:
            assert "field" in error or "message" in error, \
                f"Error item missing 'field' or 'message': {error}"
    else:
        assert "message" in response_json, \
            f"Error response missing 'message' key: {response_json}"
