# tests/test_users_api.py
# Line-by-line commented examples of API tests using requests + pytest

import requests  # HTTP client library used to send API requests
import pytest    # Testing framework used to structure and run tests


def test_list_users_returns_200_and_has_pagination(base_url):
    """Verify listing users returns 200 and expected response shape."""
    url = f"{base_url}/users"                      # Build endpoint URL for listing users
    params = {"page": 2}                           # Query parameters to request page 2
    resp = requests.get(url, params=params)        # Send GET request with query params
    assert resp.status_code == 200                 # Assert HTTP 200 OK
    body = resp.json()                             # Parse JSON body to Python dict
    assert "page" in body                          # Ensure 'page' key exists
    assert body["page"] == 2                       # Page number should match requested
    assert "data" in body                          # Response should include 'data' list
    assert isinstance(body["data"], list)          # 'data' must be a list
    assert len(body["data"]) > 0                   # There should be at least one user


def test_get_single_user_success(base_url):
    """Verify fetching a known user returns 200 and expected fields."""
    url = f"{base_url}/users/2"                    # Build endpoint URL for user id 2
    resp = requests.get(url)                       # Send GET request
    assert resp.status_code == 200                 # Expect HTTP 200 OK
    body = resp.json()                             # Parse JSON
    assert "data" in body                          # Ensure 'data' section exists
    user = body["data"]                            # Extract user object
    assert user["id"] == 2                         # Returned user id should be 2
    assert "email" in user                         # Basic field presence check
    assert user["email"].endswith("@reqres.in")    # Email domain sanity check


def test_get_single_user_not_found(base_url):
    """Verify unknown user returns 404."""
    url = f"{base_url}/users/23"                   # Nonexistent user id 23 on this API
    resp = requests.get(url)                       # Send GET request
    assert resp.status_code == 404                 # Expect HTTP 404 Not Found
    assert resp.text == "{}"                       # API returns empty JSON object as text


def test_create_user_via_post(base_url):
    """Verify we can create a user and receive 201 + echo fields."""
    url = f"{base_url}/users"                      # POST endpoint for creating users
    payload = {"name": "morpheus", "job": "leader"}# Request body to create a user
    resp = requests.post(url, json=payload)        # Send POST with JSON payload
    assert resp.status_code == 201                 # Expect HTTP 201 Created
    body = resp.json()                             # Parse JSON response
    assert body.get("name") == "morpheus"          # Name should echo back
    assert body.get("job") == "leader"            # Job should echo back
    assert "id" in body                            # New user id should be generated
    assert "createdAt" in body                     # Timestamp field should exist


def test_update_user_via_put(base_url):
    """Verify full update with PUT returns 200 and updates fields."""
    url = f"{base_url}/users/2"                    # Endpoint to update user id 2
    payload = {"name": "neo", "job": "the one"}    # Full replacement-like payload
    resp = requests.put(url, json=payload)         # Send PUT with JSON payload
    assert resp.status_code == 200                 # Expect HTTP 200 OK
    body = resp.json()                             # Parse response JSON
    assert body.get("name") == "neo"               # Name should reflect update
    assert body.get("job") == "the one"           # Job should reflect update
    assert "updatedAt" in body                     # Timestamp of update should be present


def test_partial_update_user_via_patch(base_url):
    """Verify partial update with PATCH returns 200 and updates a field."""
    url = f"{base_url}/users/2"                    # Endpoint to partially update user
    payload = {"job": "architect"}                 # Only update the 'job' field
    resp = requests.patch(url, json=payload)       # Send PATCH with JSON payload
    assert resp.status_code == 200                 # Expect HTTP 200 OK
    body = resp.json()                             # Parse JSON
    assert body.get("job") == "architect"          # Job should reflect partial update
    assert "updatedAt" in body                     # Timestamp present after update


def test_delete_user_returns_204(base_url):
    """Verify deleting a user returns 204 with no content."""
    url = f"{base_url}/users/2"                    # Endpoint to delete user id 2
    resp = requests.delete(url)                    # Send DELETE request
    assert resp.status_code == 204                 # Expect HTTP 204 No Content
    assert resp.text == ""                         # Body should be empty for 204
