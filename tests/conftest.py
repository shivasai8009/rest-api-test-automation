import json
import os
import pytest

from utils.api_client import APIClient

BASE_URL = "https://jsonplaceholder.typicode.com"
DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "test_data.json")


@pytest.fixture(scope="session")
def client():
    """One shared API client for the whole test session."""
    return APIClient(BASE_URL)


@pytest.fixture(scope="session")
def test_data():
    """Load parametrization data from the JSON file."""
    with open(DATA_FILE) as f:
        return json.load(f)
