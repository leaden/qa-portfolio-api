"""
conftest.py: fixtures compartidos por todos los tests de API.
"""
import pytest
from client.api_client import ApiClient

BASE_URL = "https://dummyjson.com"


@pytest.fixture
def api_client():
    return ApiClient(BASE_URL)
