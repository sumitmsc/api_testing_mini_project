# conftest.py
# Shared pytest fixtures for the API testing mini project

import pytest  # Import pytest to define fixtures

@pytest.fixture  # Mark the following function as a fixture available to tests
def base_url():
    # Base URL for all API endpoints in this project
    return "https://reqres.in/api"
